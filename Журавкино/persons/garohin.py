# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Из Авдалова, фамилию пишут «Гарохина» и «Гарохова». Крестила у Артемия Давидовича Анохина
# ai: (1837, женская № 5; 1839, женская № 9; 1842, женская № 7) и у Никиты Константиновича Екимова
# ai: (1842, мужская № 3).
person("elena_evstafievna_garohina",
       mention("r1:Журавкино/57-6-172/1837/birth/f5/godmother", "elena_evstafievna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f9/godmother", "elena_evstafievna_garohina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m3/godmother", "elena_evstafievna_garohava"),
       mention("r1:Журавкино/57-1-409/1842/birth/f7/godmother", "elena_evstafievna_garohova"),
       name=Name(surname="Гарохина", aliases=["Гарохова", "Гарохава"]))
