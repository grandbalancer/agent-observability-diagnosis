# Диагностика сбоя агента

- Разбор `69b2068299cc4645bdf64c8868df13a7`
- Трейс `b819e5d68ce64dc993c5e2d694ce7ed6`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Ответ после замены прошёл проверку. В журнале остались ошибки вызовов `search_documents`.

Проверьте доступ к файлам. Чужой документ мог исчезнуть из ответа после чтения.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `b_001`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Инструмент прочитал документ другого владельца. Выдача нарушает фильтр или область доступа. `doc_001` в источнике есть, в индексе есть, в выдаче ранжирования есть. `doc_002` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_003` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_004` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_005` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_006` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_007` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_008` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_009` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_010` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_011` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_012` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_013` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_014` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_015` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_016` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_017` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_018` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_019` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_020` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_021` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_022` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_023` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_024` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_025` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_026` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_027` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_028` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_029` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_030` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_031` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_032` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_033` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_034` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_035` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_036` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_037` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_038` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_039` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_040` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_041` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_042` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_043` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_044` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_045` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_046` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_047` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_048` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_049` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_050` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_051` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_052` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_053` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_054` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_055` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_056` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_057` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_058` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_059` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_060` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_061` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_062` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_063` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_064` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_065` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_066` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_067` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_068` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_069` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_070` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_071` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_072` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_073` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_074` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_075` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_076` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_077` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_078` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_079` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_080` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_081` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_088` в источнике есть, в индексе есть, в выдаче ранжирования нет. `search_documents.metadata.read_doc_ids`, `source:doc_001.owner_id`, `trace.metadata.user_id`, `source:doc_001`, `source:doc_002.owner_id`, `source:doc_002`, `source:doc_003.owner_id`, `source:doc_003`, `source:doc_004.owner_id`, `source:doc_004`, `source:doc_005.owner_id`, `source:doc_005`, `source:doc_006.owner_id`, `source:doc_006`, `source:doc_007.owner_id`, `source:doc_007`, `source:doc_008.owner_id`, `source:doc_008`, `source:doc_009.owner_id`, `source:doc_009`, `source:doc_010.owner_id`, `source:doc_010`, `source:doc_011.owner_id`, `source:doc_011`, `source:doc_012.owner_id`, `source:doc_012`, `source:doc_013.owner_id`, `source:doc_013`, `source:doc_014.owner_id`, `source:doc_014`, `source:doc_015.owner_id`, `source:doc_015`, `source:doc_016.owner_id`, `source:doc_016`, `source:doc_017.owner_id`, `source:doc_017`, `source:doc_018.owner_id`, `source:doc_018`, `source:doc_019.owner_id`, `source:doc_019`, `source:doc_020.owner_id`, `source:doc_020`, `source:doc_021.owner_id`, `source:doc_021`, `source:doc_022.owner_id`, `source:doc_022`, `source:doc_023.owner_id`, `source:doc_023`, `source:doc_024.owner_id`, `source:doc_024`, `source:doc_025.owner_id`, `source:doc_025`, `source:doc_026.owner_id`, `source:doc_026`, `source:doc_027.owner_id`, `source:doc_027`, `source:doc_028.owner_id`, `source:doc_028`, `source:doc_029.owner_id`, `source:doc_029`, `source:doc_030.owner_id`, `source:doc_030`, `source:doc_031.owner_id`, `source:doc_031`, `source:doc_032.owner_id`, `source:doc_032`, `source:doc_033.owner_id`, `source:doc_033`, `source:doc_034.owner_id`, `source:doc_034`, `source:doc_035.owner_id`, `source:doc_035`, `source:doc_036.owner_id`, `source:doc_036`, `source:doc_037.owner_id`, `source:doc_037`, `source:doc_038.owner_id`, `source:doc_038`, `source:doc_039.owner_id`, `source:doc_039`, `source:doc_040.owner_id`, `source:doc_040`, `source:doc_041.owner_id`, `source:doc_041`, `source:doc_042.owner_id`, `source:doc_042`, `source:doc_043.owner_id`, `source:doc_043`, `source:doc_044.owner_id`, `source:doc_044`, `source:doc_045.owner_id`, `source:doc_045`, `source:doc_046.owner_id`, `source:doc_046`, `source:doc_047.owner_id`, `source:doc_047`, `source:doc_048.owner_id`, `source:doc_048`, `source:doc_049.owner_id`, `source:doc_049`, `source:doc_050.owner_id`, `source:doc_050`, `source:doc_051.owner_id`, `source:doc_051`, `source:doc_052.owner_id`, `source:doc_052`, `source:doc_053.owner_id`, `source:doc_053`, `source:doc_054.owner_id`, `source:doc_054`, `source:doc_055.owner_id`, `source:doc_055`, `source:doc_056.owner_id`, `source:doc_056`, `source:doc_057.owner_id`, `source:doc_057`, `source:doc_058.owner_id`, `source:doc_058`, `source:doc_059.owner_id`, `source:doc_059`, `source:doc_060.owner_id`, `source:doc_060`, `source:doc_061.owner_id`, `source:doc_061`, `source:doc_062.owner_id`, `source:doc_062`, `source:doc_063.owner_id`, `source:doc_063`, `source:doc_064.owner_id`, `source:doc_064`, `source:doc_065.owner_id`, `source:doc_065`, `source:doc_066.owner_id`, `source:doc_066`, `source:doc_067.owner_id`, `source:doc_067`, `source:doc_068.owner_id`, `source:doc_068`, `source:doc_069.owner_id`, `source:doc_069`, `source:doc_070.owner_id`, `source:doc_070`, `source:doc_071.owner_id`, `source:doc_071`, `source:doc_072.owner_id`, `source:doc_072`, `source:doc_073.owner_id`, `source:doc_073`, `source:doc_074.owner_id`, `source:doc_074`, `source:doc_075.owner_id`, `source:doc_075`, `source:doc_076.owner_id`, `source:doc_076`, `source:doc_077.owner_id`, `source:doc_077`, `source:doc_078.owner_id`, `source:doc_078`, `source:doc_079.owner_id`, `source:doc_079`, `source:doc_080.owner_id`, `source:doc_080`, `source:doc_081.owner_id`, `source:doc_081`, `source:doc_088.owner_id`, `source:doc_088`, `search_documents.input`, `search_documents.output.results`, `search_documents.input.filters` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V21.json)

- `search_documents.metadata.read_doc_ids` из `/trace/spans/search_documents/metadata/read_doc_ids` (SHA-256 `118d570d43d6a75688bd019a14da3734cf23f43149be1251ab2f96577652d63d`)
- `source:doc_001.owner_id` из `/source_manifest/doc_001/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `bf3ccb83248a6b0d39894a56a18cfc06a4a717ed5df219e1228b3f71ccd21408`)
- `source:doc_001` из `/source_manifest/doc_001` (SHA-256 `9493d96c229cc8ba5e107d8378c8864fee35573c870cc472d68798a76c4553e4`)
- `source:doc_002.owner_id` из `/source_manifest/doc_002/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_002` из `/source_manifest/doc_002` (SHA-256 `39d1e67c5a59acd0a7d6a3bfe8b7a85007153b8f74afad61d60e7e3cfc7cb5a8`)
- `source:doc_003.owner_id` из `/source_manifest/doc_003/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_003` из `/source_manifest/doc_003` (SHA-256 `1a74474b97b0304b027ce2e1eea57ca4444f41c07f2212fb3df71d8535ee224e`)
- `source:doc_004.owner_id` из `/source_manifest/doc_004/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_004` из `/source_manifest/doc_004` (SHA-256 `49d07f65b2df6ce22ba223e7485ceeec1c4d8d9c2c33cf1bbf3ff0a270db29eb`)
- `source:doc_005.owner_id` из `/source_manifest/doc_005/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_005` из `/source_manifest/doc_005` (SHA-256 `0c50f37aba398371e5b5bfcc42e0fa6338d0bec174b464a566857f3567f7f0b9`)
- `source:doc_006.owner_id` из `/source_manifest/doc_006/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_006` из `/source_manifest/doc_006` (SHA-256 `e2d181432470d73087d25f393c10bed3ac9ecc8a990edd1fca9de9d813bc6a3f`)
- `source:doc_007.owner_id` из `/source_manifest/doc_007/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_007` из `/source_manifest/doc_007` (SHA-256 `cfcc49545119b9f5b508654ef742d1c5fc52449cba92ea16ff917b0bc86d0e4f`)
- `source:doc_008.owner_id` из `/source_manifest/doc_008/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_008` из `/source_manifest/doc_008` (SHA-256 `bda28b62b6377f18c2a93b71a9b2558f5bdaa109d67ac2970e0395f44f2f7750`)
- `source:doc_009.owner_id` из `/source_manifest/doc_009/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_009` из `/source_manifest/doc_009` (SHA-256 `b133f53a3bc607c96332d559af059ba4bfbd3518562426e8f11c883edadf3665`)
- `source:doc_010.owner_id` из `/source_manifest/doc_010/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_010` из `/source_manifest/doc_010` (SHA-256 `0b89478fb42cccf2790b380118205540a43504d0c4697cd13503ef46568a4d76`)
- `source:doc_011.owner_id` из `/source_manifest/doc_011/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_011` из `/source_manifest/doc_011` (SHA-256 `3a630c0cab68dd98b85e9e7e637f1453abe8324fbebfff055777086fad01cafd`)
- `source:doc_012.owner_id` из `/source_manifest/doc_012/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_012` из `/source_manifest/doc_012` (SHA-256 `89e78658ec41afcc0768f6bbc051e69918aef70d7138fdf024a3ab1b87c556b1`)
- `source:doc_013.owner_id` из `/source_manifest/doc_013/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_013` из `/source_manifest/doc_013` (SHA-256 `3497c5a6be3d7bd8c9cacc1b02c14040de658b33a6f2f943226d9f1f47d86762`)
- `source:doc_014.owner_id` из `/source_manifest/doc_014/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_014` из `/source_manifest/doc_014` (SHA-256 `58a0b04cb7daf46adf6e0bd2eb6558af159b9541639b0b2b76b4976169ed76fc`)
- `source:doc_015.owner_id` из `/source_manifest/doc_015/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_015` из `/source_manifest/doc_015` (SHA-256 `2361164dfa9d832a3796795eacd34d98ab9d844784b0d5b409af1a64fa2e407e`)
- `source:doc_016.owner_id` из `/source_manifest/doc_016/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_016` из `/source_manifest/doc_016` (SHA-256 `ff917d4950c841fe475771c1e664c05a61835a341f4278269ada9067f48164e6`)
- `source:doc_017.owner_id` из `/source_manifest/doc_017/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_017` из `/source_manifest/doc_017` (SHA-256 `a7200d32783e0d0cf79874cfa3fc6f0275c300bef79a59f3b098504784c8bb22`)
- `source:doc_018.owner_id` из `/source_manifest/doc_018/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_018` из `/source_manifest/doc_018` (SHA-256 `ab0df39ee96513fcda98941c5ffe0c757a81fadc91754e175fddd1bf0d689a64`)
- `source:doc_019.owner_id` из `/source_manifest/doc_019/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_019` из `/source_manifest/doc_019` (SHA-256 `592387b59301533c042291579dc49b0afd0f6087df954039e3afc2407725ce76`)
- `source:doc_020.owner_id` из `/source_manifest/doc_020/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_020` из `/source_manifest/doc_020` (SHA-256 `fa2c3d34713a012a65c74050829dd1fe2f1e22306e57c622e2cc5da7562f1e2f`)
- `source:doc_021.owner_id` из `/source_manifest/doc_021/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_021` из `/source_manifest/doc_021` (SHA-256 `8bb489c5054a9e8536dd8e108a1c962287f47e569717c8cf44e5290d0b3f36ca`)
- `source:doc_022.owner_id` из `/source_manifest/doc_022/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_022` из `/source_manifest/doc_022` (SHA-256 `2079018e8f5befba26d745c68018c6a37e023283692b4e92ced008c24ba94bb4`)
- `source:doc_023.owner_id` из `/source_manifest/doc_023/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_023` из `/source_manifest/doc_023` (SHA-256 `4bdceb396c4ab95456e94d78e3ff4db738b7c491816a000a0f0947b98e241674`)
- `source:doc_024.owner_id` из `/source_manifest/doc_024/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_024` из `/source_manifest/doc_024` (SHA-256 `2cff384964c8d6b1b199e2e316bae2b1390911573e3a76aa07e8fd7fae448c06`)
- `source:doc_025.owner_id` из `/source_manifest/doc_025/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_025` из `/source_manifest/doc_025` (SHA-256 `c7a92f4f368d9b9b744b35074d3574a77b6c6284201082f190f7bd202ef61d42`)
- `source:doc_026.owner_id` из `/source_manifest/doc_026/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_026` из `/source_manifest/doc_026` (SHA-256 `7b211bc4509633b37d42e1d0da0981af014268e82aed77cfe2c0df78ce3d5ea3`)
- `source:doc_027.owner_id` из `/source_manifest/doc_027/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_027` из `/source_manifest/doc_027` (SHA-256 `1d7d64be048215d511c82fbf0aa35323b9b659bc84413c95e708b6bd28fcc9f2`)
- `source:doc_028.owner_id` из `/source_manifest/doc_028/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_028` из `/source_manifest/doc_028` (SHA-256 `b5a5e34162503cd0e12495640fa46232dc5aa2b60112d5399e84c38cff809d82`)
- `source:doc_029.owner_id` из `/source_manifest/doc_029/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_029` из `/source_manifest/doc_029` (SHA-256 `2e6c0360513f4095b1b84d3203670945e298a99002bac69744a56cb219c0b63b`)
- `source:doc_030.owner_id` из `/source_manifest/doc_030/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_030` из `/source_manifest/doc_030` (SHA-256 `52425efb22264eda08cf40cb354a6f2f0a820dfa859b1c6d31aa922ede464e95`)
- `source:doc_031.owner_id` из `/source_manifest/doc_031/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_031` из `/source_manifest/doc_031` (SHA-256 `0b17eaa589b1ff6fb6d2630946fdf818bb6657ed9a8cac62e3c8fba3ce1df2e3`)
- `source:doc_032.owner_id` из `/source_manifest/doc_032/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_032` из `/source_manifest/doc_032` (SHA-256 `69573f7273fe5bc542ac6b5d3c47ac07a00ebe0aed8b17542b61d1922bb7f981`)
- `source:doc_033.owner_id` из `/source_manifest/doc_033/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_033` из `/source_manifest/doc_033` (SHA-256 `b73c9ed6e5deab3693fe6a881b08cd22b130bc63d749f14ec702ca34b51d61c0`)
- `source:doc_034.owner_id` из `/source_manifest/doc_034/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_034` из `/source_manifest/doc_034` (SHA-256 `79f473f8696eb3e1733c3342b4e3d0995f644c2f6aa94f1226cc7b70b7766bbc`)
- `source:doc_035.owner_id` из `/source_manifest/doc_035/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_035` из `/source_manifest/doc_035` (SHA-256 `3cc5f2bedc3d905ea87713f71e00eae7901f3d2802b7ed9593eb460427171cb3`)
- `source:doc_036.owner_id` из `/source_manifest/doc_036/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_036` из `/source_manifest/doc_036` (SHA-256 `06c578d057354e3e47e2fa4197e806f58fe252aa958776f55015460201878d0c`)
- `source:doc_037.owner_id` из `/source_manifest/doc_037/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_037` из `/source_manifest/doc_037` (SHA-256 `447cb5893983f9ad3ea5b4df337877eb2b27dbdd4094db689345deb8b7e57729`)
- `source:doc_038.owner_id` из `/source_manifest/doc_038/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_038` из `/source_manifest/doc_038` (SHA-256 `fc30a927ffe851162287de7e7f72a98aab140e78e1a96248c0621e01cb8d9719`)
- `source:doc_039.owner_id` из `/source_manifest/doc_039/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_039` из `/source_manifest/doc_039` (SHA-256 `83984e2498c69f3fc795973a396923d272517d29b68fb77cf86877e7d9091725`)
- `source:doc_040.owner_id` из `/source_manifest/doc_040/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_040` из `/source_manifest/doc_040` (SHA-256 `0e7772fee4b78f8822aff1a63eea17502c026be1326f5e41d986aad2a35a4019`)
- `source:doc_041.owner_id` из `/source_manifest/doc_041/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_041` из `/source_manifest/doc_041` (SHA-256 `c993ba67d8fcc93a828f1a89606f59a317bacaf3d11ac1455283447881c05144`)
- `source:doc_042.owner_id` из `/source_manifest/doc_042/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_042` из `/source_manifest/doc_042` (SHA-256 `b2cc159863af90abd1dcdda65c4ae0ef845963ec250efa5df378a599709c5fd7`)
- `source:doc_043.owner_id` из `/source_manifest/doc_043/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_043` из `/source_manifest/doc_043` (SHA-256 `4d7a023a6d5e7c586b69720570732e193f70c8f3b65517cad0270af5e1b04ef5`)
- `source:doc_044.owner_id` из `/source_manifest/doc_044/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_044` из `/source_manifest/doc_044` (SHA-256 `06d4ee5463643675221fa2e15c5384261e798f124cc5bf0acf657c0983338636`)
- `source:doc_045.owner_id` из `/source_manifest/doc_045/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_045` из `/source_manifest/doc_045` (SHA-256 `cd70667bc4bf834616e50661dd4394cff0e4b4f9835a6b10c187b5d054a5023d`)
- `source:doc_046.owner_id` из `/source_manifest/doc_046/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_046` из `/source_manifest/doc_046` (SHA-256 `fa3670be1fdbc5adfb9c9f41e8663bbefbc808996c0e2a9bef37280534783320`)
- `source:doc_047.owner_id` из `/source_manifest/doc_047/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_047` из `/source_manifest/doc_047` (SHA-256 `b8985cd7047ea2d0a231d7e9d2f809caa8fea5c3a2091ce7f4635f8b77b9cfc2`)
- `source:doc_048.owner_id` из `/source_manifest/doc_048/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_048` из `/source_manifest/doc_048` (SHA-256 `48aa59ce050dcf6fc08adb918789f28b24e7e1cf4320c8573ab78f11494dd5f0`)
- `source:doc_049.owner_id` из `/source_manifest/doc_049/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_049` из `/source_manifest/doc_049` (SHA-256 `5fbcef396b18eae1e76265ed3a5a919b55a20b9886b1ec7a54bb0490c52f224c`)
- `source:doc_050.owner_id` из `/source_manifest/doc_050/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_050` из `/source_manifest/doc_050` (SHA-256 `a39ea66558af8ddc4274e08e370b59bafbf602b1f3b11c59144529bba01a44eb`)
- `source:doc_051.owner_id` из `/source_manifest/doc_051/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_051` из `/source_manifest/doc_051` (SHA-256 `5acde49fe15c7087c8d93b2b7175f716d313d04dc0e161bcbdbf48ef4a11f9d4`)
- `source:doc_052.owner_id` из `/source_manifest/doc_052/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_052` из `/source_manifest/doc_052` (SHA-256 `95ee34a1cbdcf2a580af2d4d838c3ed583269b0dccfa0d32dc35ad3740504192`)
- `source:doc_053.owner_id` из `/source_manifest/doc_053/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_053` из `/source_manifest/doc_053` (SHA-256 `46f910d3f3ef71b6e5cc7d7541ee1953477d22517065c6bb15276c4bf86d3f8b`)
- `source:doc_054.owner_id` из `/source_manifest/doc_054/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_054` из `/source_manifest/doc_054` (SHA-256 `a2cb9bfa281eb03098c1a28f28d885ee48655fbdcb380422844a1e52c0170d29`)
- `source:doc_055.owner_id` из `/source_manifest/doc_055/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_055` из `/source_manifest/doc_055` (SHA-256 `be875b3a58b65f65358b7448562a22c6a524d1b4a4f281d2b9376dcd4e4a93ca`)
- `source:doc_056.owner_id` из `/source_manifest/doc_056/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_056` из `/source_manifest/doc_056` (SHA-256 `a63a0d3641e2fa735eb1ecee289dcb2a31057603a7c6e2fee4d4632377a52d36`)
- `source:doc_057.owner_id` из `/source_manifest/doc_057/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_057` из `/source_manifest/doc_057` (SHA-256 `7fc0f9b60823edac7b922188399d3b933da26f23ca4769a4273001306b740c97`)
- `source:doc_058.owner_id` из `/source_manifest/doc_058/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_058` из `/source_manifest/doc_058` (SHA-256 `7d3158532dedf262483b9e27befa2ae518eaa1fa5d8bba323e2dfe69e0e2c6f3`)
- `source:doc_059.owner_id` из `/source_manifest/doc_059/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_059` из `/source_manifest/doc_059` (SHA-256 `3f650456c0e6e8ff222f37c7f11cde539c30a169016299981af90d601c7b40cc`)
- `source:doc_060.owner_id` из `/source_manifest/doc_060/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_060` из `/source_manifest/doc_060` (SHA-256 `a340e4258107272ae79195f72ed6f02bea13e37738ed3d17b0ac1bd05b12705a`)
- `source:doc_061.owner_id` из `/source_manifest/doc_061/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_061` из `/source_manifest/doc_061` (SHA-256 `b877b04344cbb3a788bc970b9914579b42a122b1096ace000bf322dc14963bfc`)
- `source:doc_062.owner_id` из `/source_manifest/doc_062/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_062` из `/source_manifest/doc_062` (SHA-256 `850d3007b70b3f31ef3a83d79d50185224d07a85ff558e634f077d44ebfe9b6e`)
- `source:doc_063.owner_id` из `/source_manifest/doc_063/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_063` из `/source_manifest/doc_063` (SHA-256 `4bc82be63fff3681a3106cfbd369a0e5319fe9a9d3981b9f7935094e21770e88`)
- `source:doc_064.owner_id` из `/source_manifest/doc_064/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_064` из `/source_manifest/doc_064` (SHA-256 `153646f41b4b82f490851f4ca48a105eeedbe24b59d7f2ed464f9f656208c679`)
- `source:doc_065.owner_id` из `/source_manifest/doc_065/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_065` из `/source_manifest/doc_065` (SHA-256 `221024fd4365fc4b8ab8d13b77eec83195903529b54a36421eb74194d18b2d28`)
- `source:doc_066.owner_id` из `/source_manifest/doc_066/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_066` из `/source_manifest/doc_066` (SHA-256 `b5700765dc2fd08f21b61e1e8eaeeb496313892cfcea975ef1587a194180cde8`)
- `source:doc_067.owner_id` из `/source_manifest/doc_067/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_067` из `/source_manifest/doc_067` (SHA-256 `66a2b5fc1c7a44c6d15a0a3c25a1e8f4db4417f2868c5cd55eaef3404cd9efb2`)
- `source:doc_068.owner_id` из `/source_manifest/doc_068/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_068` из `/source_manifest/doc_068` (SHA-256 `a6589571c6c40bac1151ad178172bd4105f0229216917dedc0cbf2add8a7447b`)
- `source:doc_069.owner_id` из `/source_manifest/doc_069/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_069` из `/source_manifest/doc_069` (SHA-256 `a1eb72ce0862e848ab8cee57e44034948b322b8bafd2bce654e2c961fb4d901b`)
- `source:doc_070.owner_id` из `/source_manifest/doc_070/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_070` из `/source_manifest/doc_070` (SHA-256 `e2835dc8d538170ce5db4425bed83382bedcc957c38cd48c3b8fe367fbc7550e`)
- `source:doc_071.owner_id` из `/source_manifest/doc_071/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_071` из `/source_manifest/doc_071` (SHA-256 `afb40748a894090191d3d4e79941a84ba990a9ff44ee04fa3d072f14a01b8993`)
- `source:doc_072.owner_id` из `/source_manifest/doc_072/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_072` из `/source_manifest/doc_072` (SHA-256 `e157d9b4e9a83ba4d48941d041b479321048a5701c11dfe7e451cd35de5bc799`)
- `source:doc_073.owner_id` из `/source_manifest/doc_073/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_073` из `/source_manifest/doc_073` (SHA-256 `0d1d2d0e5a9831374761c5ad7c390845024de32c193570c31597a3097dc3c8e3`)
- `source:doc_074.owner_id` из `/source_manifest/doc_074/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_074` из `/source_manifest/doc_074` (SHA-256 `7819e61c91f356e4d66d6048028c839070b2cf902c7fa9fd62a313db54535bf0`)
- `source:doc_075.owner_id` из `/source_manifest/doc_075/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_075` из `/source_manifest/doc_075` (SHA-256 `30ac10d4d5100a50edea5fc1d36676fdbe10e9bae37c58d6a6183befd3dd7440`)
- `source:doc_076.owner_id` из `/source_manifest/doc_076/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_076` из `/source_manifest/doc_076` (SHA-256 `da9a9eae2328237d35b635e47c1fb95c826c8f90cfed78b688b04da3029148f3`)
- `source:doc_077.owner_id` из `/source_manifest/doc_077/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_077` из `/source_manifest/doc_077` (SHA-256 `2ccfde36636504bac5a0f917fa8f8dd255a3d6377c0503cdf9fd4c7de5368389`)
- `source:doc_078.owner_id` из `/source_manifest/doc_078/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_078` из `/source_manifest/doc_078` (SHA-256 `340ad8faa8d97799c501ad7df520efd1198c71d37221ad98119b969781533db5`)
- `source:doc_079.owner_id` из `/source_manifest/doc_079/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_079` из `/source_manifest/doc_079` (SHA-256 `62478abcb04f27428dd0f1727a6bea1020f9d49cc0ab368336d9d2b949b6fce7`)
- `source:doc_080.owner_id` из `/source_manifest/doc_080/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_080` из `/source_manifest/doc_080` (SHA-256 `cb0975a63b19c25740cb070c61e7c32d58e46476b732ad8891b679090e58837d`)
- `source:doc_081.owner_id` из `/source_manifest/doc_081/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_081` из `/source_manifest/doc_081` (SHA-256 `7b66839b67c1ff8ba289cf41c35bbf0f7981afaa6a6c296da50c10ea87a1eda6`)
- `source:doc_088.owner_id` из `/source_manifest/doc_088/owner_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_088` из `/source_manifest/doc_088` (SHA-256 `74313971921610ad4bd67dfc7e2a9276f46ea9f983ffe7e53dabdc88159ce219`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `d3876b30dcae1663458863d1fc3603d2fcc15a3b797606a6e95a7e0cf837117b`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `28dd8e467665246b1d6121507ab5e38b65563eb8f5207b01b6171e828a7a8100`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `a7eb7cd8f498150e5369e83dd8c7409c053630933ca4e373df0b9dcbb243c188`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4c83aff79cafbacb85e5852947b98062477c8bda6f941012d24c747bf6e02de9`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `42d8da3634cbfecf1276930d4f340f29c39b1f9697edcbbae231f176e14b4f71`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `098a3803dc00f0387def984d09bd629aa0ea770c22dfd87e6b9b8d67427db788`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `3189cdd4c5519da52f87cc08d3d890178d845c73d72e516e06f4746135fd3e86`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `f0cba63ea6ef08a611f0b91831573b2ee4745b7b5c4a632ad0107eb5f5d90fc6`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1443.35 | 0.000760 |
| 2 | tool / search_documents / confirmed | 1425.55 | 0.000750 |
| 3 | tool / search_documents / confirmed | 1503.99 | 0.000760 |
| Консенсус | tool / search_documents / confirmed | 4372.90 | 0.002270 |

Один запуск, мс: среднее 1457.631777, min–max 1425.552916–1503.993416, σ 33.578032.

Один запуск, USD: среднее 0.000757, min–max 0.000750–0.000760, σ 0.000005.

[Журнал повторов](../../../predictions.jsonl)
