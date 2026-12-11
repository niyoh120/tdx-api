"""TDX_* 环境变量配置解析测试。"""

from __future__ import annotations

from tdx_api.config import DEFAULT_HOST, DEFAULT_PORT, Config


def test_from_env_reads_tdx_prefix():
    config = Config.from_env(
        {
            "TDX_HOST": "0.0.0.0",
            "TDX_PORT": "9011",
            "TDX_API_KEY": "secret",
            "TDX_MAX_CONCURRENCY": "4",
            "TDX_HOSTS_STANDARD": "1.2.3.4:7709, 5.6.7.8:7709",
        }
    )
    assert config.host == "0.0.0.0"
    assert config.port == 9011
    assert config.api_key == "secret"
    assert config.max_concurrency == 4
    assert config.hosts_standard == ("1.2.3.4:7709", "5.6.7.8:7709")


def test_from_env_ignores_legacy_fa_prefix():
    config = Config.from_env({"FA_TDX_PORT": "9999", "FA_TDX_API_KEY": "legacy"})
    assert config.host == DEFAULT_HOST
    assert config.port == DEFAULT_PORT
    assert config.api_key is None
