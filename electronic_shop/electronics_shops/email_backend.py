import ssl
import logging
from django.conf import settings
from django.core.mail.backends.smtp import EmailBackend as DjangoEmailBackend

try:
    import certifi
except Exception:
    certifi = None

logger = logging.getLogger(__name__)


class CertifiEmailBackend(DjangoEmailBackend):
    """SMTP email backend that uses certifi CA bundle for TLS/SSL handshake.

    Uses `load_verify_locations` to add certifi CAs to the default context, and
    supports both `EMAIL_USE_TLS` (STARTTLS) and `EMAIL_USE_SSL` (implicit SSL).
    """

    def _build_ssl_context(self):
        ctx = ssl.create_default_context()
        if certifi is not None:
            try:
                ctx.load_verify_locations(cafile=certifi.where())
            except Exception as e:
                logger.warning("Could not load certifi CA bundle: %s", e)
        return ctx

    def open(self):
        if self.connection:
            return False

        import smtplib

        try:
            # Use implicit SSL if configured
            if getattr(self, 'use_ssl', False):
                context = self._build_ssl_context()
                self.connection = smtplib.SMTP_SSL(self.host, self.port, timeout=self.timeout, context=context)
                self.connection.ehlo()
            else:
                # plain SMTP then optionally upgrade with STARTTLS
                self.connection = smtplib.SMTP(self.host, self.port, timeout=self.timeout)
                self.connection.ehlo()

                if getattr(self, 'use_tls', False):
                    context = self._build_ssl_context()
                    # some green-ssl wrappers accept the context param; fallback if not
                    try:
                        self.connection.starttls(context=context)
                    except TypeError:
                        # older Python/eventlet may not accept context; call without it
                        self.connection.starttls()
                    self.connection.ehlo()

            if self.username:
                self.connection.login(self.username, self.password)

            return True
        except ssl.SSLCertVerificationError as cert_err:
            # Certificate verification failed. Retry insecurely in DEBUG or
            # when explicitly allowed by settings.EMAIL_ALLOW_UNVERIFIED_TLS.
            logger.warning("SSL verification failed: %s", cert_err)
            allow_unverified = getattr(settings, 'EMAIL_ALLOW_UNVERIFIED_TLS', False) or getattr(settings, 'DEBUG', False)
            if allow_unverified:
                logger.warning("Retrying SMTP connection with unverified TLS (insecure)")
                try:
                    insecure_ctx = ssl.create_default_context()
                    insecure_ctx.check_hostname = False
                    insecure_ctx.verify_mode = ssl.CERT_NONE

                    if getattr(self, 'use_ssl', False):
                        self.connection = smtplib.SMTP_SSL(self.host, self.port, timeout=self.timeout, context=insecure_ctx)
                        self.connection.ehlo()
                    else:
                        self.connection = smtplib.SMTP(self.host, self.port, timeout=self.timeout)
                        self.connection.ehlo()
                        try:
                            self.connection.starttls(context=insecure_ctx)
                        except TypeError:
                            self.connection.starttls()
                        self.connection.ehlo()

                    if self.username:
                        self.connection.login(self.username, self.password)
                    return True
                except Exception as e2:
                    logger.exception("Retry with unverified TLS failed: %s", e2)
                    if self.fail_silently:
                        return False
                    raise
            else:
                logger.exception("SSL verification failed and unverified TLS not allowed")
                if self.fail_silently:
                    return False
                raise
        except Exception as e:
            logger.exception("Failed to open SMTP connection: %s", e)
            if self.fail_silently:
                return False
            raise
