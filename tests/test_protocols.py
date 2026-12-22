import pytest

from apikit.protocols import (
    HTTPMethod,
    HTTPRequestAdapter,
    HTTPRequestParams,
    HttpSession,
)


@pytest.mark.parametrize(
    "call",
    [
        lambda: HttpSession.send(None, {}),
        lambda: HttpSession.prepare_request(None, {}),
        lambda: HttpSession.from_context(context={}),
        lambda: HttpSession.from_app_context_or_new(),
        lambda: HTTPRequestAdapter.adapt(
            None,
            url="https://example.com",
            method=HTTPMethod.GET,
            timeout=None,
            data=None,
            headers=None,
        ),
    ],
)
def test_protocol_methods_raise_not_implemented_error(call):
    with pytest.raises(NotImplementedError):
        call()


def test_http_request_params_keys_are_optional():
    assert HTTPRequestParams.__total__ is False
    assert HTTPRequestParams.__required_keys__ == frozenset()
    assert {
        "url",
        "method",
        "headers",
        "timeout",
        "json",
        "params",
        "data",
        "files",
    } <= HTTPRequestParams.__optional_keys__
