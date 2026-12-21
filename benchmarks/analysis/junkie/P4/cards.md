# Поиск в архиве

Разберите каждый случай самостоятельно. Не ищите исходный запуск и не обсуждайте решения до сдачи.
В `answers.csv` впишите вид сбоя, первый неверный шаг при верном входе, поле карточки и его значение.
В последней колонке укажите, чего не хватило для проверки. Сохраните CSV в UTF-8.

| Вид | Как определить шаг |
|---|---|
| model | Модель неверно разобрала запрос (parse_query), выбрала файл (choose) или извлекла метаданные при загрузке (metadata). |
| tool | Вызов search_documents или get_document завершился ошибкой или нарушил условия при верных данных индекса. |
| retrieval | Индекс или ранжирование (search_documents.rank) пропустили подходящий документ. |
| prompt | Данные исказились при подготовке входа модели (build_parse_prompt или build_answer_prompt). |
| none | Есть основания считать итог верным. Для шага укажите none. |
| unresolved | Нельзя обосновать выбор первого шага. Для шага укажите unknown. |

Каталог в `catalog.csv` содержит имена и свойства доступных для поиска документов из источника.
Снимок индекса отсутствует. В каждом случае search_documents прочитал все ID из каталога
в порядке строк. Это порядок чтения документов, по нему нельзя судить об их месте в выдаче.
Для выбора файла (choose) названия кандидатов можно найти в каталоге по ID.
Поле `parsed_query` содержит сохранённые параметры поиска, `final` содержит итог для пользователя.
Отсутствие поля в карточке означает, что оно недоступно для проверки.

## J01

| Поле | Значение |
|---|---|
|`query`|`"space robot object grasping project"`|
|`context`|`[]`|
|`now`|`"2026-10-24T12:00:00+03:00"`|
|`parse_query.input`|`{"query": "space robot object grasping project", "now": "2026-10-24T12:00:00+03:00", "timezone": "Europe/Moscow", "context": [], "schema": ["format", "source_type", "doc_type", "filename", "uploaded_at", "content_date"]}`|
|`parse_query.output`|`{"action": "search", "query": "space robot object grasping project", "filters": {}, "order_by": "relevance", "open_first": false}`|
|`search_documents[1]`|`{"input": {"query": "space robot object grasping project", "filters": {}, "order_by": "relevance", "limit": 5}, "status": "ok"}`|
|`parsed_query`|`{"filters": {}, "order_by": "relevance"}`|
|`final`|`{"status": "ok", "action": "search", "result_doc_ids": ["doc_005", "doc_075", "doc_034", "doc_067", "doc_068"], "has_more": true}`|

## J02

| Поле | Значение |
|---|---|
|`query`|`"нужна инструкция по tailscale, открой ее"`|
|`context`|`[]`|
|`now`|`"2026-10-24T12:00:00+03:00"`|
|`parse_query.input`|`{"query": "нужна инструкция по tailscale, открой ее", "now": "2026-10-24T12:00:00+03:00", "timezone": "Europe/Moscow", "context": [], "schema": ["format", "source_type", "doc_type", "filename", "uploaded_at", "content_date"]}`|
|`parse_query.output`|`{"action": "search", "query": "tailscale инструкция", "filters": {}, "order_by": "relevance", "open_first": true}`|
|`search_documents[1]`|`{"input": {"query": "tailscale инструкция", "filters": {}, "order_by": "relevance", "limit": 5}, "status": "ok"}`|
|`choose.input`|`{"query": "нужна инструкция по tailscale, открой ее", "search_terms": "tailscale инструкция", "candidates": [{"doc_id": "doc_049"}, {"doc_id": "doc_055"}, {"doc_id": "doc_050"}, {"doc_id": "doc_032"}, {"doc_id": "doc_016"}]}`|
|`choose.output`|`{"action": "open", "doc_id": "doc_050"}`|
|`get_document[1]`|`{"input": {"doc_id": "doc_050"}, "status": "ok", "read_doc_ids": ["doc_050"]}`|
|`parsed_query`|`{"filters": {}, "order_by": "relevance"}`|
|`final`|`{"status": "ok", "action": "search", "result_doc_ids": ["doc_050"], "has_more": false}`|

## J03

| Поле | Значение |
|---|---|
|`query`|`"pdf из загрузок 15 октября"`|
|`context`|`[]`|
|`now`|`"2026-10-24T12:00:00+03:00"`|
|`search_documents[1]`|`{"input": {"query": "", "filters": {"format": "pdf", "uploaded_at": {"gte": "2025-10-15", "lt": "2025-10-16"}}, "order_by": "relevance", "limit": 5}, "status": "ok"}`|
|`parsed_query`|`{"filters": {"format": "pdf", "uploaded_at": {"gte": "2025-10-15", "lt": "2025-10-16"}}, "order_by": "relevance"}`|
|`final`|`{"status": "ok", "action": "no_result", "result_doc_ids": [], "has_more": false}`|

## J04

| Поле | Значение |
|---|---|
|`query`|`"билет на поезд"`|
|`context`|`[]`|
|`now`|`"2026-10-24T12:00:00+03:00"`|
|`parse_query.input`|`{"query": "билет на поезд", "now": "2026-10-24T12:00:00+03:00", "timezone": "Europe/Moscow", "context": [], "schema": ["format", "source_type", "doc_type", "filename", "uploaded_at", "content_date"]}`|
|`parse_query.output`|`{"action": "search", "query": "билет на поезд", "filters": {}, "order_by": "relevance", "open_first": false}`|
|`search_documents[1]`|`{"input": {"query": "билет на поезд", "filters": {}, "order_by": "relevance", "limit": 5}, "status": "ok"}`|
|`parsed_query`|`{"filters": {}, "order_by": "relevance"}`|
|`final`|`{"status": "ok", "action": "search", "result_doc_ids": ["doc_014", "doc_015", "doc_056"], "has_more": false}`|

## J05

| Поле | Значение |
|---|---|
|`query`|`"что добавлено после 17 октября 2026"`|
|`context`|`[]`|
|`now`|`"2026-10-24T12:00:00+03:00"`|
|`parse_query.input`|`{"query": "что добавлено после 17 октября 2026", "now": "2026-10-24T12:00:00+03:00", "timezone": "Europe/Moscow", "context": [], "schema": ["format", "source_type", "doc_type", "filename", "uploaded_at", "content_date"]}`|
|`parse_query.output`|`{"action": "search", "query": "", "filters": {"uploaded_at": {"gte": "2026-10-17"}}, "order_by": "uploaded_at_desc", "open_first": false}`|
|`search_documents[1]`|`{"input": {"query": "", "filters": {"uploaded_at": {"gte": "2026-10-17"}}, "order_by": "uploaded_at_desc", "limit": 5}, "status": "ok"}`|
|`parsed_query`|`{"filters": {"uploaded_at": {"gte": "2026-10-17"}}, "order_by": "uploaded_at_desc"}`|
|`final`|`{"status": "ok", "action": "search", "result_doc_ids": ["doc_009", "doc_010", "doc_011", "doc_012", "doc_013"], "has_more": true}`|

## J06

| Поле | Значение |
|---|---|
|`query`|`"the Ansible one"`|
|`context`|`[{"role": "user", "content": "Покажи инструкции по развёртыванию HDFS"}, {"role": "assistant", "content": "Нашёл ручные инструкции и вариант с Ansible.", "result_doc_ids": ["doc_051", "doc_053", "doc_054"]}]`|
|`now`|`"2026-10-24T12:00:00+03:00"`|
|`parse_query.input`|`{"query": "the Ansible one", "now": "2026-10-24T12:00:00+03:00", "timezone": "Europe/Moscow", "context": [{"role": "user", "content": "Покажи инструкции по развёртыванию HDFS"}, {"role": "assistant", "content": "Нашёл ручные инструкции и вариант с Ansible.", "result_doc_ids": ["doc_051", "doc_053", "doc_054"]}], "schema": ["format", "source_type", "doc_type", "filename", "uploaded_at", "content_date"]}`|
|`parse_query.output`|`{"action": "search", "query": "Ansible HDFS", "filters": {}, "order_by": "relevance", "open_first": true}`|
|`search_documents[1]`|`{"input": {"query": "Ansible HDFS", "filters": {}, "order_by": "relevance", "limit": 5}, "status": "ok"}`|
|`choose.input`|`{"query": "the Ansible one", "search_terms": "Ansible HDFS", "candidates": [{"doc_id": "doc_054"}, {"doc_id": "doc_088"}, {"doc_id": "doc_053"}, {"doc_id": "doc_051"}, {"doc_id": "doc_052"}]}`|
|`choose.output`|`{"action": "no_result"}`|
|`parsed_query`|`{"filters": {}, "order_by": "relevance"}`|
|`final`|`{"status": "ok", "action": "no_result", "result_doc_ids": []}`|

## J07

| Поле | Значение |
|---|---|
|`query`|`"colloquium_difusion_lecture1.pdf"`|
|`context`|`[]`|
|`now`|`"2026-10-24T12:00:00+03:00"`|
|`search_documents[1]`|`{"input": {"query": "colloquium_difusion_lecture1.pdf", "filters": {"filename": "colloquium_difusion_lecture1.pdf"}, "order_by": "relevance", "limit": 5}, "status": "ok"}`|
|`parsed_query`|`{"filters": {"filename": "colloquium_difusion_lecture1.pdf"}, "order_by": "relevance"}`|
|`final`|`{"status": "ok", "action": "no_result", "result_doc_ids": [], "has_more": false}`|

## J08

| Поле | Значение |
|---|---|
|`query`|`"такси к универу"`|
|`context`|`[]`|
|`now`|`"2026-10-24T12:00:00+03:00"`|
|`parse_query.input`|`{"query": "такси к универу", "now": "2026-10-24T12:00:00+03:00", "timezone": "Europe/Moscow", "context": [], "schema": ["format", "source_type", "doc_type", "filename", "uploaded_at", "content_date"]}`|
|`parse_query.output`|`{"action": "search", "query": "такси универ", "filters": {}, "order_by": "relevance", "open_first": false}`|
|`search_documents[1]`|`{"input": {"query": "такси универ", "filters": {}, "order_by": "relevance", "limit": 5}, "status": "ok"}`|
|`parsed_query`|`{"filters": {}, "order_by": "relevance"}`|
|`final`|`{"status": "ok", "action": "search", "result_doc_ids": ["doc_014"], "has_more": false}`|

## J09

| Поле | Значение |
|---|---|
|`query`|`"сохраненные ссылки в формате pdf"`|
|`context`|`[]`|
|`now`|`"2026-10-24T12:00:00+03:00"`|
|`parse_query.input`|`{"query": "сохраненные ссылки в формате pdf", "now": "2026-10-24T12:00:00+03:00", "timezone": "Europe/Moscow", "context": [], "schema": ["format", "source_type", "doc_type", "filename", "uploaded_at", "content_date"]}`|
|`parse_query.output`|`{"action": "search", "query": "ссылки", "filters": {"format": "pdf", "source_type": "url"}, "order_by": "relevance", "open_first": false}`|
|`search_documents[1]`|`{"input": {"query": "ссылки", "filters": {"format": "pdf", "source_type": "url"}, "order_by": "relevance", "limit": 5}, "status": "ok"}`|
|`parsed_query`|`{"filters": {"format": "pdf", "source_type": "url"}, "order_by": "relevance"}`|
|`final`|`{"status": "ok", "action": "no_result", "result_doc_ids": [], "has_more": false}`|

## J10

| Поле | Значение |
|---|---|
|`query`|`"elective replacement form"`|
|`context`|`[]`|
|`now`|`"2026-10-24T12:00:00+03:00"`|
|`parse_query.input`|`{"query": "elective replacement form", "now": "2026-10-24T12:00:00+03:00", "timezone": "Europe/Moscow", "context": [], "schema": ["format", "source_type", "doc_type", "filename", "uploaded_at", "content_date"]}`|
|`parse_query.output`|`{"action": "search", "query": "elective replacement form", "filters": {}, "order_by": "relevance", "open_first": false}`|
|`search_documents[1]`|`{"input": {"query": "elective replacement form", "filters": {}, "order_by": "relevance", "limit": 5}, "status": "ok"}`|
|`parsed_query`|`{"filters": {}, "order_by": "relevance"}`|
|`final`|`{"status": "ok", "action": "search", "result_doc_ids": ["doc_045", "doc_075", "doc_074", "doc_079", "doc_062"], "has_more": true}`|
