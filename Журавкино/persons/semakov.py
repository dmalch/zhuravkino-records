# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Known, Name, mention, person

person("fedor_gavriilovich_semakov",
       mention("r1:Журавкино/57-4-1244/1915/marriage/5/groom", "fedor_gavriilovich_semakov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/696/person", "fedor_gavriilovich_semakov"))

# ai: Дочь Василия Яковлевича Чудаева и Мавры Фокиной, 7 лет в ревизии 1850 года (двор 89); в 1861
# ai: году (№ 20), 18 лет, вышла за Никиту Павловича Семакова. Позднейшие записи расходятся: в
# ai: 1862-м (женская № 45) жена Никиты названа «Марфа Васильева», в 1908-м «Матрона Григорьева».
person("matrona_vasilevna_semakova",
       mention("r1:Журавкино/12-1-1767/1850/household/89/member10", "matrona_vasilevna"),
       name=Name(given="Матрёна"),
       known=[Known(Name(surname="Семакова", maiden="Чудаева"))])
