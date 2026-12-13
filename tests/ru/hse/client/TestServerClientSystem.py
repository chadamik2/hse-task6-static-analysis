import os
import shutil
import time
from pathlib import Path
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client

LOCAL_SERVER_URL = "http://localhost:7000"


def _wait_api(process: Popen, timeout_s: float = 12.0) -> None:
    api = ApiClient(LOCAL_SERVER_URL)
    deadline = time.monotonic() + timeout_s
    while process.poll() is None and time.monotonic() < deadline:
        # The balance route is registered last. This read uses no existing account.
        response = api.get_balance("readiness-check", 0)
        if response.code == OperationResponse.NOT_LOGGED:
            return
        time.sleep(0.1)
    raise RuntimeError(f"Server API did not become ready at {LOCAL_SERVER_URL}")


def _stop_server(process: Popen) -> None:
    try:
        process.communicate(input="stop\n", timeout=5)
    except TimeoutExpired:
        process.terminate()
        try:
            process.wait(timeout=3)
        except TimeoutExpired:
            process.kill()
            process.wait(timeout=3)


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield
            return

        project_root = Path(__file__).resolve().parents[4]
        jar_path = project_root / "server" / "HomeTask04Java.jar"
        java = shutil.which("java")
        if java is None:
            raise RuntimeError("Java 17 is required for the system tests")
        working_dir = tmp_path_factory.mktemp("hse-java-server")
        log = working_dir / "server.log"
        with log.open("wb") as output:
            process = Popen(
                [java, "-jar", str(jar_path)],
                cwd=working_dir,
                stdin=PIPE,
                stdout=output,
                stderr=STDOUT,
                text=True,
            )
            try:
                _wait_api(process)
                yield
            except RuntimeError as error:
                raise RuntimeError(
                    f"{error}\n{log.read_text(errors='replace')}"
                ) from error
            finally:
                _stop_server(process)

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", LOCAL_SERVER_URL), None)

    def test_client_register_success(self):
        # arrange
        login = f"register_{uuid4().hex}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert isinstance(account.active_session, int)

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        login = f"relogin_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert isinstance(account.active_session, int)

        self.client.logout(account)

    def test_api_ping_success(self):
        if os.getenv("SERVER_URL"):
            pytest.skip("The local status endpoint is used by this test")
        api = ApiClient(LOCAL_SERVER_URL)
        assert api.ping("localhost", retry_count=1)

    def test_client_deposit_and_withdraw(self):
        account = self.client.register(f"loginBalance_{uuid4().hex}", "test-password")
        assert account is not None
        assert self.client.deposit(account, 100.0) == 100.0
        assert self.client.withdraw(account, 25.0) == 75.0
        assert self.client.get_balance(account) == 75.0
        self.client.logout(account)
