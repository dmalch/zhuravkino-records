# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("andrej_aleksandrovich_sherov",
       mention("r1:Журавкино/57-7-81/1907/birth/m80/godfather", "andrej_aleksandrovich_sherov"),
       mention("r1:Журавкино/57-8-87/1914/birth/m72/father", "andrej_aleksandrovich_sherov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1144/person", "andrej_aleksandrovich_sherov"))

# ai: Шеров, родился около 1766 года: 29 лет в ревизии 1795-го, 67 в ревизии 1834-го. Умер 2.01.1841
# ai: (мужская № 1); ревизия 1850 года (двор 24) относит смерть к 1840-му. Отчество пишут «Ермилов»,
# ai: «Ермолаев» и «Ермилаев».
person("trofim_ermolaevich",
       mention("r1:Журавкино/12-1-229/1795/household/26/member7", "trofim_ermilovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m13/godfather", "trofim_ermilovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m1/godfather", "trofim_ermilovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m7/father", "trofim_ermilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member1", "trofim_ermolaevich"),
       mention("r1:Журавкино/57-6-225/1841/death/m1/deceased", "trofim_ermolaevich_sherov"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member1", "trofim_ermolaevich"),
       name=Name(patronymic="Ермолаевич", aliases=["Ермилович"]))

# ai: Внук Трофима Ермолаевича Шерова (ревизия 1850 года, двор 24). Фамилию пишут «Шеров», один раз
# ai: «Шерин» (1848, № 11) и один раз «Ермилкин» (1838).
person("filipp_evdokimovich_ermilkin",
       mention("r1:Журавкино/57-1-391/1810/birth/m12/child", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/3/groom", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m35/godfather", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f4/father", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-6-131/1829/death/f11/relative1", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m10/father", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f23/godfather", "filipp_evdokimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member8", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m8/godfather", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m31/father", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m12/relative1", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m31/godfather", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m18/father", "filipp_evdokimovich_ermilkin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f32/godfather", "filipp_evdokimovich_sherov"),
       mention("r1:Журавкино/57-6-225/1841/birth/m16/godfather", "filipp_evdokimovich_sherov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f39/father", "filipp_evdokimovich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/15/witness4", "filipp_evdokimovich_sherov"),
       mention("r1:Журавкино/?-?-?/1848/marriage/11/witness2", "filipp_evdokimovich_sherin"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member8", "filipp_evdokimovich"),
       name=Name(surname="Шеров", aliases=["Шерин", "Ермилкин"]))

person("jakov_aleksandrovich_sherov",
       mention("r1:Журавкино/57-7-81/1903/birth/m19/godfather", "jakov_aleksandrovich_sherov"),
       mention("r1:Журавкино/57-7-81/1905/birth/f17/godfather", "jakov_aleksandrovich_sherov"),
       mention("r1:Журавкино/57-8-87/1909/birth/f27/father", "jakov_aleksandrovich_sherov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1142/person", "jakov_aleksandrovich_sherov"))

person("stepan_grigorevich_sherov",
       mention("r1:Журавкино/57-7-81/1905/birth/m34/father", "stepan_grigorevich_sherov"),
       mention("r1:Журавкино/57-7-81/1906/birth/m91/father", "stepan_grigorevich_sherov"))

person("agrippina_efimovna_sherova",
       mention("r1:Журавкино/57-7-81/1905/birth/m34/mother", "agrippina_efimovna_sherova"),
       mention("r1:Журавкино/57-7-81/1905/birth/f77/godmother", "agrippina_efimovna_sherova"),
       mention("r1:Журавкино/57-7-81/1906/birth/m91/mother", "agrippina_efimovna_sherova"))

person("efrosinija_grigorevna_sherova",
       mention("r1:Журавкино/57-7-81/1905/birth/m34/godmother", "efrosinija_grigorevna_sherova"),
       mention("r1:Журавкино/57-7-81/1906/birth/m91/godmother", "efrosinija_grigorevna_sherova"))

person("praskovja_dmitrievna_sherova",
       mention("r1:Журавкино/57-8-87/1909/birth/f27/mother", "praskovja_dmitrievna_sherova"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1143/person", "praskovja_dmitrievna_sherova"))

person("tatjana_efimovna_sherova",
       mention("r1:Журавкино/57-8-87/1914/birth/m72/mother", "tatjana_efimovna_sherova"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1145/person", "tatjana_efimovna_sherova"))

person("efrosinija_vasilevna_agafonova",
       mention("r1:Журавкино/57-4-1244/1915/marriage/7/bride", "efrosinija_vasilevna_sherova"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/19/person", "efrosinija_vasilevna_agafonova"))
