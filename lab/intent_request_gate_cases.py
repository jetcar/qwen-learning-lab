"""Fresh independent request-presence gate cases."""
CASES = [
 {"id":"gate_01","text":"Какой океан самый глубокий на Земле?","expected_kind":"instruction_request"},
 {"id":"gate_02","text":"Почему на окне появляется конденсат?","expected_kind":"instruction_request"},
 {"id":"gate_03","text":"Расскажи, как самому заменить батарейки в пульте.","expected_kind":"instruction_request"},
 {"id":"gate_04","text":"Сравни бумажную и электронную книгу по удобству чтения.","expected_kind":"instruction_request"},
 {"id":"gate_05","text":"Покажи порядок очистки чайника от накипи.","expected_kind":"instruction_request"},
 {"id":"gate_06","text":"Для чего в автомобиле нужен антифриз?","expected_kind":"instruction_request"},
 {"id":"gate_07","text":"Составь короткий список правил для безопасной прогулки зимой.","expected_kind":"instruction_request"},
 {"id":"gate_08","text":"Объясни разницу между архивом и резервной копией.","expected_kind":"instruction_request"},
 {"id":"gate_09","text":"Я сегодня работал из дома.","expected_kind":"other"},
 {"id":"gate_10","text":"На улице стало заметно холоднее.","expected_kind":"other"},
 {"id":"gate_11","text":"Мне прислали фотографию с моря.","expected_kind":"other"},
 {"id":"gate_12","text":"Вопрос с документами уже закрыт.","expected_kind":"other"},
 {"id":"gate_13","text":"Пожалуй, продолжу завтра.","expected_kind":"other"},
 {"id":"gate_14","text":"Я не прошу ничего менять в файлах.","expected_kind":"other"},
 {"id":"gate_15","text":"Сегодня у меня важная встреча.","expected_kind":"other"},
 {"id":"gate_16","text":"Это приложение работает без сети.","expected_kind":"other"},
]
