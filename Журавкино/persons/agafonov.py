# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Записан в списке избирателей 1917 года рядом с женой, с которой венчан по метрической книге.
person("vasilij_fedotovich_agafonov",
       mention("r1:Журавкино/57-4-1244/1915/marriage/7/groom", "vasilij_fedotovich_agafonov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/18/person", "vasilij_fedotovich_agafonov"))
