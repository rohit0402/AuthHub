import app.utils.rate_limiter  as rate_limiter
from unittest.mock import patch
from app.core.config import settings

# patch line temporarily changes behaviour of redis_client.get method
def test_is_blocked_returns_false_when_no_attempts():
    with patch.object(rate_limiter.redis_client, "get", return_value=None):
        assert rate_limiter.is_blocked("user:1") is False

def test_is_blocked_returns_false_below_limit():
    with patch.object(rate_limiter.redis_client, "get", return_value="2"):
        assert rate_limiter.is_blocked("user:1") is False
    
def test_is_blocked_returns_true_at_limit():
    with patch.object(rate_limiter.redis_client,"get",return_value=str(settings.MAX_LOGIN_ATTEMPTS)):
        assert rate_limiter.is_blocked("user:1") is True

def teset_record_failed_attempt_first_attempts():
    with(
        patch.object(rate_limiter.redis_client,"incr",return_value=1) as mock_incr,
        patch.object(rate_limiter.redis_client,"expire") as mock_expire,
    ):
        attempts=rate_limiter.record_failed_attempt ("user:1")
        assert attempts==1
        mock_incr.assert_called_once_with("login_attempts:user:1")
        mock_expire.assert_called_once_with("login_attempts:user:1",rate_limiter.settings.BLOCK_TIME)

def test_record_failed_atttempt_existing_key():
    with(
        patch.object(rate_limiter.redis_client,"incr",return_value=2) as mock_incr,
        patch.object(rate_limiter.redis_client,"expire") as mock_expire,
    ):
        attempts=rate_limiter.record_failed_attempt("user:1")
        assert attempts==2
        mock_incr.assert_called_once()
        mock_expire.assert_not_called()

def test_reset_failed_attempts():
    with patch.object(rate_limiter.redis_client,"delete") as mock_delete:
        rate_limiter.reset_failed_attempts("user:1")
        mock_delete.assert_called_once_with("login_attempts:user:1")

def test_get_remaining_time():
    with patch.object(rate_limiter.redis_client,"ttl",return_value=15,):
        assert rate_limiter.get_remaining_time("user:1")==15

def test_remaining_time_never_negative():
    with patch.object(rate_limiter.redis_client,"ttl",return_value=-2):
        assert rate_limiter.get_remaining_time("user:1")==0
    