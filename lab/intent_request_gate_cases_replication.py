"""Independent replication cases for request-presence gating."""
CASES = [
 {"id":"gate_r2_01","text":"Какой металл лучше проводит электричество?","expected_kind":"instruction_request"},
 {"id":"gate_r2_02","text":"Зачем перед покраской грунтуют стену?","expected_kind":"instruction_request"},
 {"id":"gate_r2_03","text":"Покажи, как самому настроить будильник на часах.","expected_kind":"instruction_request"},
 {"id":"gate_r2_04","text":"Опиши последовательность приготовления риса в кастрюле.","expected_kind":"instruction_request"},
 {"id":"gate_r2_05","text":"Чем отличается облачное хранение от локального диска?","expected_kind":"instruction_request"},
 {"id":"gate_r2_06","text":"Расскажи, почему возникает радуга.","expected_kind":"instruction_request"},
 {"id":"gate_r2_07","text":"Какие бывают способы утепления окна?","expected_kind":"instruction_request"},
 {"id":"gate_r2_08","text":"Составь памятку о правильном поливе комнатных растений.","expected_kind":"instruction_request"},
 {"id":"gate_r2_09","text":"Я вернулся поздно и сразу лёг спать.","expected_kind":"other"},
 {"id":"gate_r2_10","text":"В комнате горит настольная лампа.","expected_kind":"other"},
 {"id":"gate_r2_11","text":"Моя посылка приехала утром.","expected_kind":"other"},
 {"id":"gate_r2_12","text":"Мы уже обсудили этот вопрос.","expected_kind":"other"},
 {"id":"gate_r2_13","text":"На выходных поеду к родственникам.","expected_kind":"other"},
 {"id":"gate_r2_14","text":"Я ничего не хочу менять в настройках.","expected_kind":"other"},
 {"id":"gate_r2_15","text":"У нас закончился чай.","expected_kind":"other"},
 {"id":"gate_r2_16","text":"Это письмо пришло без вложения.","expected_kind":"other"},
]
