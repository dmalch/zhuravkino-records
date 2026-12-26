# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ivan_fedorovich_feodulov",
       mention("r1:Журавкино/57-4-1244/1915/birth/f35/father", "ivan_fedorovich_feodulov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/937/person", "ivan_fedorovich_fedulov"),
       name=Name(aliases=["Федулов"]))

person("varvara_jakovlevna_feodulova",
       mention("r1:Журавкино/57-4-1244/1915/birth/f35/mother", "varvara_jakovlevna_feodulova"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/938/person", "varvara_jakovlevna_fedulova"),
       name=Name(aliases=["Федулова"]))
