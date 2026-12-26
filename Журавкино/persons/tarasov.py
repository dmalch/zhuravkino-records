# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("zahar_ivanovich_tarasov",
       mention("r1:Журавкино/57-7-81/1904/birth/m30/father", "zahar_ivanovich_tarasov"),
       mention("r1:Журавкино/57-7-81/1906/birth/m96/father", "zahar_ivanovich_tarasov"))

person("evdokija_antonovna_tarasova",
       mention("r1:Журавкино/57-7-81/1904/birth/m30/mother", "evdokija_antonovna_tarasova"),
       mention("r1:Журавкино/57-7-81/1906/birth/m96/mother", "evdokija_antonovna_tarasova"))
