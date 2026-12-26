# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Death, Known, Name, mention, person

# ai: Сын Кирилла Фёдоровича; в 1841 году отчество написано по деду, «Фёдоров». Жена Прасковья
# ai: Климентовна.
person("ignatij_kirillovich_sereshkin",
       mention("r1:Журавкино/57-6-148/1832/marriage/12/groom", "ignatij_kirillovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/36/member5", "ignatij_kirillovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m12/father", "ignatij_kirillovich_sereshkin"),
       mention("r1:Журавкино/57-6-181/1838/birth/f31/godfather", "ignatij_kirillovich"),
       mention("r1:Журавкино/57-6-225/1841/birth/m5/father", "ignatij_fedorovich_sereshkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f24/godfather", "ignatij_kirillovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/40/member2", "ignatij_kirillovich"),
       name=Name(aliases=["Федорович"]))

person("praskovja_klimentovna_sereshkina",
       mention("r1:Журавкино/57-6-148/1832/marriage/12/bride", "praskovja_iosifovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/36/member6", "praskovja"),
       mention("r1:Журавкино/57-6-181/1838/birth/m12/mother", "praskovja_klimentovna_sereshkina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f16/godmother", "praskovja_klimentovna_sereshkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m5/mother", "praskovja_klimentovna_sereshkina"),
       name=Name(patronymic="Климентьевна", aliases=["Климентовна", "Иосифовна"]),
       known=[Known(Death(after=1850))])

person("vasilij_kirillovich_sereshkin",
       mention("r1:Журавкино/57-6-172/1837/marriage/16/groom", "vasilij_kirillovich_sereshkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m27/father", "vasilij_kirillovich"))
