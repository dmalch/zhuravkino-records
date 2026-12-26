# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Known, Name, Residence, mention, person

person("agafja_fedorovna",
       mention("r1:Журавкино/12-1-229/1795/household/42/member9", "agafja_fedorovna"),
       name=Name(surname="Реткина"))

person("stepanida_moiseevna",
       mention("r1:Журавкино/57-1-395/1817/birth/f12/child", "stepanida_moiseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/57/member3", "stepanida_moiseevna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m17/godmother", "stepanida_moiseevna"),
       mention("r1:Журавкино/57-6-172/1837/marriage/10/bride", "stepanida_moiseevna"),
       name=Name(surname="Реткина", aliases=["Стефанида", "Цыбина"]),
       fixed=[Residence("Пичевка")])

person("ivan_avtonomovich_retkin",
       mention("r1:Анаево/57-1-404/1835/marriage/13/witness3", "ivan_avtonomovich_retkin"),
       known=[Known(Birth(Date(1797)))])
