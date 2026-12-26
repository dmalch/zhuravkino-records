# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Жена Агапита Тимофеевича Шумбасова, венчаны 5.11.1839 (№ 10). Агафья Гавриловна Шумбасова —
# ai: другая женщина, первая жена его брата Фрола.
person("agafja_nikitichna_shumbasova",
       mention("r1:Журавкино/57-1-405/1839/marriage/10/bride", "agafja_nikitichna_ketaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member15", "agafja_nikitichna"))
