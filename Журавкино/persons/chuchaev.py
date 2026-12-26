# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Крестила у Василия Яковлевича Чудаева в 1821 (женская № 22), 1839 (мужская № 28) и 1843
# ai: (женская № 6) годах, а он у неё — в 1827 (мужская № 4), 1832 (мужская № 16), 1835 (женская №
# ai: 12) и 1837 (женская № 6): по-видимому, брат и сестра. Венчана в 1822 году.
person("agafja_jakovlevna",
       mention("r1:Журавкино/57-6-102/1821/birth/f22/godmother", "agafja_jakovlevna"),
       mention("r1:Журавкино/57-6-105/1822/marriage/8/bride", "agafja_jakovlevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m16/mother", "agafja_jakovlevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member6", "agafja"),
       mention("r1:Журавкино/57-1-404/1835/marriage/1/witness4", "agafja_jakovlevna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f12/mother", "agafja_jakovlevna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f6/mother", "agafja_jakovlevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m28/godmother", "agafja_jakovlevna_chuchaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/71/member4", "agafja_jakovlevna"))
