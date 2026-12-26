# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Венчан в 1837 году (№ 14), отец в 1842-м (мужская № 9).
person("dmitrij_ivanovich_lagunov",
       mention("r1:Журавкино/57-6-172/1837/marriage/14/groom", "dmitrij_ivanovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/m9/father", "dmitrij_ivanovich_lagunov"))

person("praskovja_petrovna_lagunova",
       mention("r1:Журавкино/57-6-172/1837/marriage/14/bride", "praskovja_petrovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/m9/mother", "praskovja_petrovna_lagunova"))

person("evdokija_ivanovna_lagunova",
       mention("r1:Журавкино/57-6-181/1838/birth/m25/godmother", "evdokija_ivanovna_lagunova"),
       mention("r1:Журавкино/57-1-409/1842/birth/m9/godmother", "evdokija_ivanovna_lagunova"))
