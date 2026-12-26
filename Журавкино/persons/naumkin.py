# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("pavel_ermolaevich_naumkin",
       mention("r1:Журавкино/57-7-81/1903/birth/m48/godfather", "pavel_ermolaevich_naumkin"),
       mention("r1:Журавкино/57-7-81/1905/birth/f25/godfather", "pavel_ermolaevich_naumkin"),
       mention("r1:Журавкино/57-8-87/1909/marriage/12/witness2", "pavel_ermolaevich_naumkin"),
       mention("r1:Журавкино/57-8-87/1909/birth/m52/godfather", "pavel_ermolaevich_naumkin"),
       mention("r1:Журавкино/card/wwi/chelovek_gospital22452555/person", "pavel_ermolaevich_naumkin"))

person("harlampij_ermolaevich_naumkin",
       mention("r1:Журавкино/57-8-87/1909/marriage/12/groom", "harlampij_ermolaevich_naumkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/486/person", "harlampij_ermolaevich_naumkin"))
