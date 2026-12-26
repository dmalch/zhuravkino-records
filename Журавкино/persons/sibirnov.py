# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Фамилию пишут по-разному: «Кичаев» в венчании 1841 года, «Сибирнов» в 1842-м, «Сибирков» в
# ai: записи о смерти дочери.
person("kirill_grigorevich",
       mention("r1:Журавкино/57-6-102/1821/birth/m2/child", "kirill_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/77/member7", "kirill_grigorevich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/1/groom", "kirill_grigorevich_kichaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f5/father", "kirill_grigorevich_sibirnov"),
       mention("r1:Журавкино/57-1-409/1842/death/f11/relative1", "kirill_grigorevich_sibirkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/87/member3", "kirill_grigorevich"),
       name=Name(surname="Сибирнов", aliases=["Кичаев", "Сибирков"]))

# ai: Жена Кирилла Григорьевича Сибирнова; фамилию мужа пишут и «Кичаев».
person("pelageja_evdokimovna",
       mention("r1:Журавкино/57-6-225/1841/marriage/1/bride", "pelageja_evdokimovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/f5/mother", "pelageja_evdokimovna_sibirnova"),
       mention("r1:Журавкино/12-1-1767/1850/household/87/member7", "pelageja_evdokimovna"),
       name=Name(aliases=["Кичаева"]))

# ai: Дочь Кирилла Григорьевича: родилась 20.01.1842 (женская № 5), умерла 3.06.1842 (женская № 11),
# ai: «5 месяцев». Фамилия в записи о смерти «Сибиркова».
person("ksenija_kirillovna_sibirnova",
       mention("r1:Журавкино/57-1-409/1842/birth/f5/child", "ksenija_kirillovna_sibirnova"),
       mention("r1:Журавкино/57-1-409/1842/death/f11/deceased", "ksenija_kirillovna"),
       name=Name(aliases=["Сибиркова"]))

# ai: Крестила в 1842 (женская № 5) и 1843 (мужская № 26) годах; во второй записи она «Сибирякова».
# ai: Что это одна женщина, видно только по имени, отчеству и сходной фамилии.
person("natalja_grigorevna_sibirnova",
       mention("r1:Журавкино/57-1-409/1842/birth/f5/godmother", "natalja_grigorevna_sibirnova"),
       mention("r1:Журавкино/57-6-245/1843/birth/m26/godmother", "natalja_grigorevna_sibirjakova"),
       name=Name(aliases=["Сибирякова"]))
