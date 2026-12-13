# Дополнительный анализ тестового кода

Эти команды запускаются отдельно. В основной цепочке Vulture и Bandit проверяют `src`, а выполнение тестов проверяет pytest.

## Vulture

Команда `python -m vulture tests` вернула 3 до и после правок. При совместном анализе `python -m vulture src tests` на итоговом проекте я получил те же 84 сообщения. Выборка из вывода:

| Находка | До | После | Что означает |
| --- | ---: | ---: | --- |
| `encoded_password`, `encodedIncorrect`, `manager` | 32 | 0 | Мёртвые присваивания. Результат нигде не использовался, удалил. |
| `activeSession` | 1 | 0 | Опечатка в установке тестовой сессии. Исправил на `active_session`. |
| `return_value` | 78 | 78 | Ложное срабатывание. Мок читает значение, когда тестируемый код вызывает подменённый метод. |
| `side_effect` | 5 | 5 | Ложное срабатывание. Мок применяет заданное поведение при вызове, в том числе поочерёдно выдаёт ответы из списка. |
| `server_for_tests` | 1 | 1 | Ложное срабатывание. Фикстуру вызывает pytest через `autouse=True`. |

### До

```text
tests\ru\hse\client\TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:105: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
```

### После

```text
tests\ru\hse\client\TestServerClientSystem.py:39: unused method 'server_for_tests' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:24: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:125: unused attribute 'side_effect' (60% confidence)
```

## Bandit

Команда `python -m bandit -r tests` вернула 1 в обоих прогонах. Лимиты по уровню и подавления для тестового сканирования не использовал.

| Правило | До | После | Разбор |
| --- | ---: | ---: | --- |
| `B101` | 142 | 147 | Утверждения pytest проверяют результат теста. Это ожидаемые срабатывания вне кода приложения. |
| `B105` | 33 | 33 | Пароли — синтетические значения для моков авторизации в тестах без сервера. Это не учётные данные. |
| `B110` | 2 | 0 | В старой фикстуре подавлялись любые исключения при остановке. В новой обработка выделена для `TimeoutExpired`, а остановка выполняется и при сбое запуска. |
| `B311` | 2 | 0 | `randint(0, 2000)` использовался для имён тестовых аккаунтов. Секреты из него не получали, но возможны совпадения. Заменил на `uuid4`. |
| `B404`, `B603` | 2 | 2 | Фикстура запускает Java из `PATH` со списком фиксированных аргументов и абсолютным путём к учебному JAR. Данные API не передаются в аргументы, оболочка не участвует. |
| `B607` | 1 | 0 | Фикстура явно находит Java через `shutil.which` и передаёт найденный путь. |

### До

```text
tests\ru\hse\client\TestServerClientSystem.py:80:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:20:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests\ru\hse\client\TestServerClientSystem.py:53:8  [B110:try_except_pass] Try, Except, Pass detected.
tests\ru\hse\client\TestServerClientSystem.py:73:21  [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
tests\ru\hse\client\TestServerClientSystem.py:5:0  [B404:blacklist] Consider possible security implications associated with the subprocess module.
tests\ru\hse\client\TestServerClientSystem.py:35:18  [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
tests\ru\hse\client\TestServerClientSystem.py:35:18  [B607:start_process_with_partial_path] Starting a process with a partial executable path

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 182
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 33
		High: 149
Files skipped (0):
```

### После

```text
tests\ru\hse\client\TestServerClientSystem.py:85:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:20:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests\ru\hse\client\TestServerClientSystem.py:5:0  [B404:blacklist] Consider possible security implications associated with the subprocess module.
tests\ru\hse\client\TestServerClientSystem.py:56:22  [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 182
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 33
		High: 149
Files skipped (0):
```
