def test_nonce():
    from deploy_keys.deploy import nonce
    assert nonce() == 0
