# Диагностика проекта до исправлений

Первый прогон я сделал на исходном архиве. Во втором исправил только отступ объявления `call_register` в копии `AccountManager.py`. Ниже приведён вывод этих прогонов. Для Black приведены список файлов и итоговая строка, для Pyrefly — строки сообщений без указателей на исходник, для Bandit — правила, позиции и сводка.

## Исходный архив

### Black · код 123

`python -m black --check --diff .`

```text
would reformat .\src\ru\hse\client\Client.py
would reformat .\src\ru\hse\IAuthorizationSource.py
would reformat .\src\ru\hse\client\ApiClient.py
would reformat .\src\ru\hse\OperationException.py
would reformat .\tests\ru\hse\client\TestServerClientSystem.py
would reformat .\src\ru\hse\IAccountDataSource.py
error: cannot format .\src\ru\hse\client\AccountManager.py: cannot use --safe with this file; failed to parse source file AST: unindent does not match any outer indentation level (<unknown>, line 117)
would reformat .\src\ru\hse\Account.py
would reformat .\src\ru\hse\OperationResponse.py
would reformat .\tests\ru\hse\client\TestServerlessClientIntegrationAuth.py
would reformat .\tests\ru\hse\client\TestServerlessAccountManagerAuth.py
would reformat .\tests\ru\hse\client\TestServerlessAccountModuleData.py
would reformat .\tests\ru\hse\client\TestServerlessClientIntegrationData.py
12 files would be reformatted, 3 files would be left unchanged, 1 file would fail to reformat.
```

### Flake8 · код 1

`python -m flake8 src --extend-ignore=CCR001`

```text
src\ru\hse\Account.py:1:1: F401 'string' imported but unused
src\ru\hse\Account.py:15:13: F821 undefined name 'random'
src\ru\hse\Account.py:31:80: E501 line too long (81 > 79 characters)
src\ru\hse\Account.py:40:80: E501 line too long (83 > 79 characters)
src\ru\hse\Account.py:45:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:47:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:55:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:65:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:67:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:86:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:88:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:91:37: W292 no newline at end of file
src\ru\hse\IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src\ru\hse\IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src\ru\hse\IAccountDataSource.py:17:13: W292 no newline at end of file
src\ru\hse\IAuthorizationSource.py:21:13: W292 no newline at end of file
src\ru\hse\OperationException.py:9:34: W292 no newline at end of file
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src\ru\hse\OperationResponse.py:5:1: F401 'javaobj' imported but unused
src\ru\hse\OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src\ru\hse\OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
src\ru\hse\OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
src\ru\hse\OperationResponse.py:69:82: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
src\ru\hse\OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src\ru\hse\OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
src\ru\hse\OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
src\ru\hse\OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
src\ru\hse\OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
src\ru\hse\OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
src\ru\hse\OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
src\ru\hse\OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
src\ru\hse\OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
src\ru\hse\OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
src\ru\hse\OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
src\ru\hse\OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
src\ru\hse\OperationResponse.py:140:106: W292 no newline at end of file
src\ru\hse\client\AccountManager.py:117:75: E999 IndentationError: unindent does not match any outer indentation level
src\ru\hse\client\ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src\ru\hse\client\ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src\ru\hse\client\ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:31:16: F821 undefined name 'timeout'
src\ru\hse\client\ApiClient.py:36:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:41:5: E303 too many blank lines (2)
src\ru\hse\client\ApiClient.py:58:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:69:80: E501 line too long (111 > 79 characters)
src\ru\hse\client\ApiClient.py:73:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:89:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:95:1: W293 blank line contains whitespace
src\ru\hse\client\ApiClient.py:114:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:134:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:136:80: W292 no newline at end of file
src\ru\hse\client\Client.py:11:80: E501 line too long (83 > 79 characters)
src\ru\hse\client\Client.py:103:28: W292 no newline at end of file
```

### Когнитивная сложность · код 1

`python -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

```text
src\ru\hse\Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src\ru\hse\Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src\ru\hse\Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src\ru\hse\OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)
```

### Pyrefly · код 1

`python -m pyrefly check --config pyrefly.toml`

```text
ERROR Could not find name `random` [unknown-name]
ERROR Cannot set item in `list[None]` [unsupported-operation]
ERROR Expected a callable, got `str` [not-callable]
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `call_register` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `call_login` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
ERROR Parse error: unindent does not match any outer indentation level [parse-error]
ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
ERROR Parse error: unindent does not match any outer indentation level [parse-error]
ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
ERROR Parse error: unindent does not match any outer indentation level [parse-error]
ERROR Function declared to return `bool`, but one or more paths are missing an explicit `return` [bad-return]
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
ERROR Parse error: unindent does not match any outer indentation level [parse-error]
ERROR Parse error: unindent does not match any outer indentation level [parse-error]
ERROR Parse error: Expected dedent, found end of file [parse-error]
ERROR Could not find name `timeout` [unknown-name]
ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `logout` [missing-attribute]
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
 INFO 39 errors
```

### Vulture · код 3

`python -m vulture src`

```text
src\ru\hse\client\AccountManager.py:117: unindent does not match any outer indentation level at "def call_login(self, login: str, password: str) -> OperationResponse:"
src\ru\hse\Account.py:2: unused import 'Optional' (90% confidence)
src\ru\hse\Account.py:8: unused class 'Account' (60% confidence)
src\ru\hse\Account.py:19: unused method 'get_login' (60% confidence)
src\ru\hse\Account.py:22: unused method 'get_active_session' (60% confidence)
src\ru\hse\Account.py:60: unreachable code after 'return' (100% confidence)
src\ru\hse\Account.py:90: unused method 'init_data_storage' (60% confidence)
src\ru\hse\client\ApiClient.py:1: unused import 'closing' (90% confidence)
src\ru\hse\client\ApiClient.py:2: unused import 'urlencode' (90% confidence)
src\ru\hse\client\ApiClient.py:93: unused method 'ping_server' (60% confidence)
src\ru\hse\client\ApiClient.py:96: unused method 'ping' (60% confidence)
src\ru\hse\client\ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src\ru\hse\client\Client.py:7: unused class 'Client' (60% confidence)
src\ru\hse\client\Client.py:16: unused method 'get_account_manager' (60% confidence)
src\ru\hse\IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src\ru\hse\IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src\ru\hse\OperationResponse.py:3: unused import 'Optional' (90% confidence)
src\ru\hse\OperationResponse.py:3: unused import 'Union' (90% confidence)
src\ru\hse\OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src\ru\hse\OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src\ru\hse\OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src\ru\hse\OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src\ru\hse\OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src\ru\hse\OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src\ru\hse\OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
```

### Bandit · код 1

`python -m bandit -r src`

```text
src\ru\hse\Account.py:15:12  [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
src\ru\hse\OperationResponse.py:2:0  [B403:blacklist] Consider possible security implications associated with pickle module.
src\ru\hse\client\ApiClient.py:4:0  [B404:blacklist] Consider possible security implications associated with the subprocess module.
src\ru\hse\client\ApiClient.py:25:23  [B113:request_without_timeout] Call to requests without timeout
src\ru\hse\client\ApiClient.py:53:23  [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
src\ru\hse\client\ApiClient.py:49:23  [B113:request_without_timeout] Call to requests without timeout
src\ru\hse\client\ApiClient.py:69:23  [B113:request_without_timeout] Call to requests without timeout
src\ru\hse\client\ApiClient.py:81:23  [B113:request_without_timeout] Call to requests without timeout
src\ru\hse\client\ApiClient.py:94:15  [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
src\ru\hse\client\ApiClient.py:97:15  [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
src\ru\hse\client\ApiClient.py:105:23  [B113:request_without_timeout] Call to requests without timeout
src\ru\hse\client\ApiClient.py:125:23  [B113:request_without_timeout] Call to requests without timeout

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 3
		Medium: 6
		High: 3
	Total issues (by confidence):
		Undefined: 0
		Low: 6
		Medium: 0
		High: 6
Files skipped (1):
	src\ru\hse\client\AccountManager.py (syntax error while parsing AST from file)
```

### pytest · код 2

`python -m pytest -q`

```text
E   IndentationError: unindent does not match any outer indentation level
=========================== short test summary info ===========================
ERROR tests/ru/hse/client/TestServerClientSystem.py
ERROR tests/ru/hse/client/TestServerlessAccountManagerAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationData.py
!!!!!!!!!!!!!!!!!!! Interrupted: 4 errors during collection !!!!!!!!!!!!!!!!!!!
4 errors in 0.42s
```

## Диагностическая копия с исправленным отступом

### Black · код 1

```text
13 files would be reformatted, 3 files would be left unchanged.
```

### Flake8 · код 1

```text
src\ru\hse\Account.py:1:1: F401 'string' imported but unused
src\ru\hse\Account.py:15:13: F821 undefined name 'random'
src\ru\hse\Account.py:31:80: E501 line too long (81 > 79 characters)
src\ru\hse\Account.py:40:80: E501 line too long (83 > 79 characters)
src\ru\hse\Account.py:45:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:47:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:55:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:65:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:67:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:86:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:88:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:91:37: W292 no newline at end of file
src\ru\hse\IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src\ru\hse\IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src\ru\hse\IAccountDataSource.py:17:13: W292 no newline at end of file
src\ru\hse\IAuthorizationSource.py:21:13: W292 no newline at end of file
src\ru\hse\OperationException.py:9:34: W292 no newline at end of file
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src\ru\hse\OperationResponse.py:5:1: F401 'javaobj' imported but unused
src\ru\hse\OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src\ru\hse\OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
src\ru\hse\OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
src\ru\hse\OperationResponse.py:69:82: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
src\ru\hse\OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src\ru\hse\OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
src\ru\hse\OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
src\ru\hse\OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
src\ru\hse\OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
src\ru\hse\OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
src\ru\hse\OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
src\ru\hse\OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
src\ru\hse\OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
src\ru\hse\OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
src\ru\hse\OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
src\ru\hse\OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
src\ru\hse\OperationResponse.py:140:106: W292 no newline at end of file
src\ru\hse\client\AccountManager.py:1:1: F401 'atexit' imported but unused
src\ru\hse\client\AccountManager.py:2:1: F401 'threading' imported but unused
src\ru\hse\client\AccountManager.py:4:1: F401 'collections' imported but unused
src\ru\hse\client\AccountManager.py:5:1: F401 'typing.Dict' imported but unused
src\ru\hse\client\AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
src\ru\hse\client\AccountManager.py:19:80: E501 line too long (93 > 79 characters)
src\ru\hse\client\AccountManager.py:32:80: E501 line too long (87 > 79 characters)
src\ru\hse\client\AccountManager.py:34:80: E501 line too long (97 > 79 characters)
src\ru\hse\client\AccountManager.py:36:80: E501 line too long (93 > 79 characters)
src\ru\hse\client\AccountManager.py:42:80: E501 line too long (112 > 79 characters)
src\ru\hse\client\AccountManager.py:48:80: E501 line too long (120 > 79 characters)
src\ru\hse\client\AccountManager.py:65:80: E501 line too long (115 > 79 characters)
src\ru\hse\client\AccountManager.py:70:80: E501 line too long (112 > 79 characters)
src\ru\hse\client\AccountManager.py:76:80: E501 line too long (153 > 79 characters)
src\ru\hse\client\AccountManager.py:88:59: E225 missing whitespace around operator
src\ru\hse\client\AccountManager.py:94:80: E501 line too long (115 > 79 characters)
src\ru\hse\client\AccountManager.py:102:80: E501 line too long (82 > 79 characters)
src\ru\hse\client\AccountManager.py:106:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\AccountManager.py:114:80: E501 line too long (102 > 79 characters)
src\ru\hse\client\AccountManager.py:115:80: E501 line too long (90 > 79 characters)
src\ru\hse\client\AccountManager.py:126:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\AccountManager.py:135:80: E501 line too long (102 > 79 characters)
src\ru\hse\client\AccountManager.py:136:80: E501 line too long (90 > 79 characters)
src\ru\hse\client\AccountManager.py:142:80: E501 line too long (98 > 79 characters)
src\ru\hse\client\AccountManager.py:151:80: E501 line too long (98 > 79 characters)
src\ru\hse\client\AccountManager.py:155:80: E501 line too long (112 > 79 characters)
src\ru\hse\client\AccountManager.py:159:80: E501 line too long (109 > 79 characters)
src\ru\hse\client\AccountManager.py:174:80: E501 line too long (121 > 79 characters)
src\ru\hse\client\AccountManager.py:183:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src\ru\hse\client\ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src\ru\hse\client\ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:31:16: F821 undefined name 'timeout'
src\ru\hse\client\ApiClient.py:36:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:41:5: E303 too many blank lines (2)
src\ru\hse\client\ApiClient.py:58:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:69:80: E501 line too long (111 > 79 characters)
src\ru\hse\client\ApiClient.py:73:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:89:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:95:1: W293 blank line contains whitespace
src\ru\hse\client\ApiClient.py:114:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:134:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:136:80: W292 no newline at end of file
src\ru\hse\client\Client.py:11:80: E501 line too long (83 > 79 characters)
src\ru\hse\client\Client.py:103:28: W292 no newline at end of file
```

### Когнитивная сложность · код 1

```text
src\ru\hse\Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src\ru\hse\Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src\ru\hse\Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src\ru\hse\OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)
```

### Pyrefly · код 1

```text
ERROR Could not find name `random` [unknown-name]
ERROR Cannot set item in `list[None]` [unsupported-operation]
ERROR Expected a callable, got `str` [not-callable]
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
ERROR Could not find name `timeout` [unknown-name]
ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
ERROR Cannot index into `Collection[OperationException]` [bad-index]
ERROR Cannot index into `Collection[OperationException]` [bad-index]
ERROR Cannot index into `Collection[OperationException]` [bad-index]
 INFO 18 errors
```

### Vulture · код 3

```text
src\ru\hse\Account.py:60: unreachable code after 'return' (100% confidence)
src\ru\hse\client\AccountManager.py:1: unused import 'atexit' (90% confidence)
src\ru\hse\client\AccountManager.py:5: unused import 'Dict' (90% confidence)
src\ru\hse\client\ApiClient.py:1: unused import 'closing' (90% confidence)
src\ru\hse\client\ApiClient.py:2: unused import 'urlencode' (90% confidence)
src\ru\hse\client\ApiClient.py:93: unused method 'ping_server' (60% confidence)
src\ru\hse\client\ApiClient.py:96: unused method 'ping' (60% confidence)
src\ru\hse\client\ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src\ru\hse\client\Client.py:7: unused class 'Client' (60% confidence)
src\ru\hse\client\Client.py:16: unused method 'get_account_manager' (60% confidence)
src\ru\hse\IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src\ru\hse\IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src\ru\hse\OperationResponse.py:3: unused import 'Union' (90% confidence)
src\ru\hse\OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src\ru\hse\OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src\ru\hse\OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src\ru\hse\OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src\ru\hse\OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src\ru\hse\OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src\ru\hse\OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
```

### Bandit · код 1

```text
src\ru\hse\Account.py:15:12  [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
src\ru\hse\OperationResponse.py:2:0  [B403:blacklist] Consider possible security implications associated with pickle module.
src\ru\hse\client\AccountManager.py:29:4  [B107:hardcoded_password_default] Possible hardcoded password: ''
src\ru\hse\client\AccountManager.py:98:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
src\ru\hse\client\AccountManager.py:118:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
src\ru\hse\client\AccountManager.py:139:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
src\ru\hse\client\ApiClient.py:4:0  [B404:blacklist] Consider possible security implications associated with the subprocess module.
src\ru\hse\client\ApiClient.py:25:23  [B113:request_without_timeout] Call to requests without timeout
src\ru\hse\client\ApiClient.py:53:23  [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
src\ru\hse\client\ApiClient.py:49:23  [B113:request_without_timeout] Call to requests without timeout
src\ru\hse\client\ApiClient.py:69:23  [B113:request_without_timeout] Call to requests without timeout
src\ru\hse\client\ApiClient.py:81:23  [B113:request_without_timeout] Call to requests without timeout
src\ru\hse\client\ApiClient.py:94:15  [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
src\ru\hse\client\ApiClient.py:97:15  [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
src\ru\hse\client\ApiClient.py:105:23  [B113:request_without_timeout] Call to requests without timeout
src\ru\hse\client\ApiClient.py:125:23  [B113:request_without_timeout] Call to requests without timeout

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 7
		Medium: 6
		High: 3
	Total issues (by confidence):
		Undefined: 0
		Low: 6
		Medium: 1
		High: 9
Files skipped (0):
```

Вывод после исправлений опубликован в [GitHub Actions](https://github.com/chadamik2/hse-task6-static-analysis/actions/workflows/static-analysis.yml).
