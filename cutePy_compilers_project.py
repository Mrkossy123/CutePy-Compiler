#KOSTANTINOS-ANDRIANOS KOSSYVAKIS AM:4294 cse74294
#STYLIANI PANTELINA LEIVADITOU AM:3268 cse63268

#1h fash Ulopoihsh lektikou kai Syntaktikou analuth vasizomenoi sthn eikonikh glwssa CutePy


#BASIKH IDEA LEKTIKOU

#O lektikos analuths entopizei ola ta tokens(dhladh tis desmeumenes lexeis ths glwssas cutePy)enos arxeiou .cpy
#Me thn ektelesh ths synarthshs lex_anal() pou ulopoiei ton lektiko analuth tou metafrasth me  ena arxeio kwdika .cpy 8a prepei na epistrefontai 1)kwdikos-dld mia akeraia antistoixia tou ka8e token 2)To token pou entopisthke dld h desmeumenh lexh 3)h grammh tou arxeiou eisodou pou entopisthke to ka8e token
#NOTE_TO_SELF:Ena token mporei na exei pli8os panw apo 1 symvolo px #{,#} me bash ths syntaxh ths glwssas cutePy

import string
import sys
import math 

f=open(sys.argv[1],"r")#Anoigma arxeiou .cpy gia diavasma
#ARXEIO DINETAI WS ORISMA MAIN

Quads_file=open("Test_IntCode.int","w")#Arxeio sto opoio Grafontai oi 4ades tou endiamesou Kwdika
symbol_file=open("Test_SymbCode.sym","w")#Arxeio sto opoio grafetai o pinakas symvolwn
final_file=open("FINAL.asm","w")#Arxeio telikou kwdika me katalhxh asm

#------------------------------------------------------------------------------------------------
#Katastaseis peperasmenou automatou to opoio prosomoiwnetai ston pinaka metavashs
#8ewrhsame oti oi katastaseis q einai oi grammes tou pinaka metavashs

q_start=0#arxiki katastasi
q_dig=1#katastasi pshfiou
q_idk=2#katastasi grammatos
q_asgn=3# an dw = dhladh katastasi ana8eshs perimenw an 8a dw == h kati allo 
q_smaller=4# exw dei < katastasi mikroterou meta perimenw an 8a dw to = h kati allo
q_larger=5# exw dei > katastasi megaluterou mata perimenw an 8a dw to = h kati allo

#DIKES MAS EPINOHSEIS GIA TIS KATASTASEIS
q_comment=6# katastasi sxoliou an meta apo q_hashtag dw dollario
q_hashtag=7# Katastasi emfanishs Hashtag dld exw dei hashtag 
q_div=8#Katastasi gia diairesh an exei vre8ei mono ena \ kai perimenw meta ti xarakthras 8a mou er8ei an den er8ei / paw se ERROR katastasi
q_end_hashtag=9#Katastasi kleisimatos hashtag dhladh exw hdh dei katastasi sxoliou kai blepw #
q_exclamation=10#Epipleon Katastash an dw thaumastiko !


#------------------------------------------------------------------------------------------------
#Kwdikopoihsh-antistoixhsh xarakthrwn se akeraious(8EWRHSAME OTI ANTISTOIXOUN SE STHLES TOU PINAKA METAVASEWN O OPOIOS PROSOMOIWNEI TO AUTOMATO)

digits_char=0#Pshfia 0 ews 9
letters_char=1# Grammata

#a8roistikoi xarakthres
plus_char=2# +
minus_char=3# -

#Pollaplasiastikoi xarakthres
mul_char=4# *
div_char=5# /

#Group symbols
left_agkistro_char=6# {
right_agkistro_char=7# }
left_parenthesi_char=8# (
right_parenthesi_char=9# )
left_agkili_char=10# [
right_agkili_char=11# ]

#delimeters
upperLower_dot_char=12# :
erwthmatiko_char=13# ;
koma_char=14# ,

#Xarakthres gia sygkrish
assignment_char=15# =
smaller_than_char=16# <
larger_than_char=17# >

#Gia ta sxolia
dollar_char=18# $
hashtag_char=19# #

#Loipoi KRUFOI xarakthres 
EOF_char=20#
non_acceptable_char=21
autakia_char=22#" "
backslashes_char=23#\n \t
space_char=24# 
underscore_char=25# _
#Updated character
exclamation_char=26#!(Epipros8etos xarakthras)

#---------------------------------------------------------------------------------------
#Tokens pou prokuptoun
#Ana8etw sta tokens mou enan akeraio kwdiko wste na epistrafei sthn o8onh mazi me auton kata thn ektelesh ths synarthshs lex_anal

number_token=100#num token

id_token=101#keywrd h identifier token

#add tokens
add_token=102#+
minus_token=103#-

#mul tokens
mul_token=104#*
div_token=105#//

#Group symbol tokens
left_agkistro_token=106# #{
right_agkistro_token=107# #}
left_parenthesi_token=108#(
right_parenthesi_token=109#)
left_agkili_token=110#[
right_agkili_token=111#]


#delimeter tokens
koma_token=112#,
erwthmatiko_token=113#;
upperLowerDot_token=114#:

#ana8esi token
assignment_token=115# exw dei = solo anathesi

#rel_tokens(Gia sygkrish)
smallerThan_token=116# <
largerThan_token=117# >
smallerORequal_token=118# <=
largerORequal_token=119# >=
equal_token=120#exw dei == meta apo ison etuxe na dw =
NOT_EQUAL_token=121#!= diaforo token

#Epipleon tokens
EOF_token=123#TELOS arxeiou
autakia_token=124#" "



#Potential errors kata thn prosomoiwsh tou automatou ston pinaka metavasewn
ERROR_AKUROS_XARAKTHRAS=5000#ERROR_MH_APODEKTO_SYMBOLO
ERROR_LEFT_AGKISTRO_XWRIS_HASTHTAG=5001#ERROR_LEFT_AGGISTRO_MONO_TOU
ERROR_RIGHT_AGKISTRO_XWRIS_HASHTAG=5002#ERROR_RIGHT_AGGISTRO_MONO_TOU
ERROR_DOLLARIO_SOLO=5003#ERROR_DOLLARIO_MONO_TOU
ERROR_META_APO_PSIFIO_GRAMMA=5004#ERROR_PSIFIO_GRAMMA
ERROR_HASHTAG=5005#ERROR_HASHTAG_MONO_TOU
ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA=5006#ERROR_SLASH_MONO_TOU
ERROR_EOF_SE_SXOLIA=5007#ERROR_ANOIGMA_SXOLIWN_ME_EOF

#EPIPLEON PERIPTWSEIS PI8ANWN ERRORS
ERROR_PANW_APO_30_CHARAKTIRES=5008#APO EKFWNHSH
ERROR_EXCLAMATION_SOLO=5011#PETUXA THAUMASTIKO MONO TOU


#EDW ORIZETAI PINAKAS METAVASHS
trans_lst=[
    #1h Grammh q_start Katastash Ekkinhshs 
    [q_dig,q_idk,add_token,minus_token,mul_token,q_div,ERROR_LEFT_AGKISTRO_XWRIS_HASTHTAG,ERROR_RIGHT_AGKISTRO_XWRIS_HASHTAG,
    left_parenthesi_token,right_parenthesi_token,left_agkili_token,right_agkili_token,upperLowerDot_token,erwthmatiko_token,
    koma_token,q_asgn,q_smaller,q_larger,ERROR_DOLLARIO_SOLO,q_hashtag,EOF_token,ERROR_AKUROS_XARAKTHRAS,autakia_token,q_start,
    q_start,q_idk,q_exclamation],

    #2h Grammh q_dig Eida pshfio 
   [q_dig,ERROR_META_APO_PSIFIO_GRAMMA,number_token,number_token,number_token,number_token,number_token,number_token,number_token,
   number_token,number_token,number_token,number_token,number_token,number_token,number_token,number_token,number_token,number_token,
   number_token,number_token,ERROR_AKUROS_XARAKTHRAS,number_token,number_token,number_token,number_token,number_token],

   #3h Grammh q_idk Eida gramma
   [q_idk,q_idk,id_token,id_token,id_token,id_token,id_token,id_token,id_token,id_token,id_token,
   id_token,id_token,id_token,id_token,id_token,id_token,id_token,id_token,id_token,id_token,ERROR_AKUROS_XARAKTHRAS,id_token,id_token,id_token,q_idk,id_token],

   #4h Grammh q_asgn Eida xarakthra '=' 
   [assignment_token,assignment_token,assignment_token,assignment_token,assignment_token,assignment_token,assignment_token,
   assignment_token,assignment_token,assignment_token,assignment_token,assignment_token,assignment_token,assignment_token,assignment_token,equal_token,
   assignment_token,assignment_token,assignment_token,assignment_token,assignment_token,ERROR_AKUROS_XARAKTHRAS,assignment_token,assignment_token,assignment_token,assignment_token,assignment_token],
   
   #5h Grammh q_smaller Eida xarakthra '<' 
   [smallerThan_token,smallerThan_token,smallerThan_token,smallerThan_token,smallerThan_token,smallerThan_token,smallerThan_token,smallerThan_token,smallerThan_token,
   smallerThan_token,smallerThan_token,smallerThan_token,smallerThan_token,smallerThan_token,smallerThan_token,smallerORequal_token,smallerThan_token,smallerThan_token,
   smallerThan_token,smallerThan_token,smallerThan_token,ERROR_AKUROS_XARAKTHRAS,smallerThan_token,smallerThan_token,smallerThan_token,smallerThan_token,smallerThan_token],

    #6h Grammh q_larger Eida xarakthra '>'
    [largerThan_token,largerThan_token,largerThan_token,largerThan_token,largerThan_token,largerThan_token,largerThan_token,largerThan_token,largerThan_token,
    largerThan_token,largerThan_token,largerThan_token,largerThan_token,largerThan_token,largerThan_token,largerORequal_token,largerThan_token,largerThan_token,
    largerThan_token,largerThan_token,largerThan_token,ERROR_AKUROS_XARAKTHRAS,largerThan_token,largerThan_token,largerThan_token,largerThan_token,largerThan_token],

    #7h Grammh q_comment dld exw dei #$ Eimai mesa se sxolio 
    [q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,
    q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_end_hashtag,ERROR_EOF_SE_SXOLIA,
    q_comment,q_comment,q_comment,q_comment,q_comment,q_comment],

    #8h Grammh q_hashtag vre8hke symvolo hashtag sto programma 
    [ERROR_HASHTAG,q_idk,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG,left_agkistro_token,right_agkistro_token,ERROR_HASHTAG,
    ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG,
    q_comment,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_AKUROS_XARAKTHRAS,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG,ERROR_HASHTAG],

    #9h Grammh q_div bre8hke ena ksebarko / sto programma 
    [ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,
    ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,div_token,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,
    ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,
    ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,
    ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,
    ERROR_AKUROS_XARAKTHRAS,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA,ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA],

    #10h grammh q_end_hashtag mesa se sxolio vlepw hashtag 
    [q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,
    q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_comment,q_start,q_end_hashtag,ERROR_EOF_SE_SXOLIA,
    q_comment,q_comment,q_comment,q_comment,q_comment,q_comment],
    
    #11h Grammh q_exclamation PETYXA !
    [ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,
    ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,NOT_EQUAL_token,
    ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_AKUROS_XARAKTHRAS,ERROR_EXCLAMATION_SOLO,
    ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO,ERROR_EXCLAMATION_SOLO]
    
]

#Se mia lista(1D pinakas) orizontai oi desmeumenes lexeis Ths glwssas CutePy
standard_words=["def","#declare","int","input","while","print",
                "if","__name__","__main__","else","return","and","or","not"]

#Tokens desmeumenwn lexewn
def_token=200
declare_token=201
int_token=202
input_token=203
while_token=204
print_token=205
if_token=206
name_token=207
main_token=208
else_token=209
return_token=210
and_token=211
or_token=212
not_token=213

    
#-------------------------------------------------------------------------------------------------

line=1#To orizw ektos synarthshs gia na ananewnetai h grammh se ka8e token pou vriskw(global metavlhth)

#ULOPOIHSH SYNARTHSHS lex_anal() pou prosomoiwnei ton lektiko analuth
def lex_anal():
        running_q=q_start#H trexousa katastash arxikopoieitai sto q_start arxikh katastash
        new_token=""#Edw arxikopoieitai to token
        token_data=[]#Edw rpistrefontai ta stoixeia tou ka8e token pou bre8hke 
        global line
        line_count=line
        
        while(running_q>=0 and running_q<=10):#Oso den exei sxhmatistei kapoio token(Briskomai dhladh se endiamesh katastash)
            c=f.read(1)#Se ka8e epanalipsi diavazw enan xarakthra apo to arxeio eisodou
                
            #Gia ka8e xarakthra pou diavazw autos antistoixizetai se mia sthlh tou pinaka metavasewn elegxw dld ka8e xarakthra pou diavazw apo to arxeio.cpy
            if(c in list(string.digits)):
                read_char=digits_char
            elif(c in list(string.ascii_letters)):
                read_char=letters_char
            elif(c=='+'):
                read_char=plus_char
            elif(c=='-'):
                read_char=minus_char
            elif(c=='*'):
                read_char=mul_char
            elif(c=='/'):
                read_char=div_char
            elif(c=='{'):
                read_char=left_agkistro_char
            elif(c=='}'):
                read_char=right_agkistro_char
            elif(c=='('):
                read_char=left_parenthesi_char
            elif(c==')'):
                read_char=right_parenthesi_char
            elif(c=='['):
                read_char=left_agkili_char
            elif(c==']'):
                read_char=right_agkili_char
            elif(c==':'):
                read_char=upperLower_dot_char
            elif(c==';'):
                read_char=erwthmatiko_char
            elif(c==','):
                read_char=koma_char
            elif(c=='='):
                read_char=assignment_char
            elif(c=='<'):
                read_char=smaller_than_char
            elif(c=='>'):
                read_char=larger_than_char
            elif(c=='$'):
                read_char=dollar_char
            elif(c=='#'):
                read_char=hashtag_char
            elif(c==''):
                read_char=EOF_char
            elif(c=='"'):
                    read_char=autakia_char
            elif(c=='\n' or c=='\t'):
                if(c=='\n'):
                    line_count=line_count+1
                read_char=backslashes_char
            elif (c==' '):
                read_char=space_char 
            elif (c=='_'):
                read_char=underscore_char
            elif(c=='!'):
                read_char=exclamation_char
            else:
                read_char=non_acceptable_char               
                
            # Xrisimopoio pinaka metavaseon (grammi = katastasi, stili = xaraktiras) 
            running_q=trans_lst[running_q][read_char]#Xrhsimopoiw ton pinaka o opoios prosomoiwnei to peperasmeno automato wste na katalhxw se token

            if(len(new_token)<30):#AN TO TOKEN UPERBAINEI TOUS 30 XARAKTHRES TOTE PROKUPTEI SFALMA
                if(running_q!=q_start and running_q!=q_comment and running_q!=q_end_hashtag):
                    new_token=new_token+c#GIA NA SXHMATISTEI TO TOKEN XARAKTHRA-XARAKTHRA
                if(running_q==q_start):
                    new_token=''
            else:
                running_q=ERROR_PANW_APO_30_CHARAKTIRES

        #EDW SXHMATISTHKE TO TOKEN KA8E FORA POU KALEITAI H lex_anal()
        if(running_q==number_token or running_q==id_token or running_q==assignment_token or running_q==smallerThan_token or running_q==largerThan_token):
                new_token=new_token[:-1]#KANW ELEGXO GIA NA MHN SYMPERILH8FEI O EPOMENOS XARAKTHRAS APO TO TOKEN POU BRE8HKE
                if (c=='\n'):
                        line_count=line_count-1
                c=f.seek(f.tell()-1,0)
               

        #ELEGXOS AN PROEKUPSE KAPOIO LEKTIKO ERROR STO PROGRAMMA EISODOU
        if(running_q==ERROR_AKUROS_XARAKTHRAS):
                print("ERROR:PETAXTHKE AKYRO SYMVOLO")
        elif(running_q==ERROR_LEFT_AGKISTRO_XWRIS_HASTHTAG):
                print("ERROR:{ XWRIS HASHTAG ARISTERA")
        elif(running_q==ERROR_RIGHT_AGKISTRO_XWRIS_HASHTAG):
                print("ERROR:} XWRIS HASHTAG DEXIA")
        elif(running_q==ERROR_DOLLARIO_SOLO):
                print("ERROR:$ KSEBARKO STO PROGRAMMA")
        elif(running_q==ERROR_META_APO_PSIFIO_GRAMMA):
                print("ERROR:META APO PSHFIO BRE8HKE GRAMMA")
        elif(running_q==ERROR_HASHTAG):
                print("ERROR:# VRE8HKE KSEBARKO STON KWDIKA")
        elif(running_q==ERROR_SLASH_XWRIS_ALLO_SLASH_DEXIA):
                print("ERROR:BRE8HKE / MONO TOU STON KWDIKA")
        elif(running_q==ERROR_EOF_SE_SXOLIA):
                print("ERROR:TO ARXEIO TERMATIZEI MESA STA SXOLIA")
        elif(running_q==ERROR_PANW_APO_30_CHARAKTIRES):
                print("ERROR:TO TOKEN KSEPERNAEI TOUS 30 XARAKTHRES")
        elif(running_q==ERROR_EXCLAMATION_SOLO):
                print("ERROR:PETUXA THAUMASTIKO MONO TOU")
        
        #AN TO TOKEN POU PROEKUPSE EINAI Identifier KANW ELEGXO AN AYTO EINAI DESMEUMENH LEXH
        if(running_q==id_token):
            if(new_token in standard_words):
                if(new_token=="def"):
                    running_q=def_token
                elif(new_token=="#declare"):
                    running_q=declare_token
                elif(new_token=="int"):
                    running_q=int_token
                elif(new_token=="input"):
                    running_q=input_token
                elif(new_token=="while"):
                    running_q=while_token
                elif(new_token=="print"):
                    running_q=print_token
                elif(new_token=="if"):
                    running_q=if_token
                elif(new_token=="__name__"):
                    running_q=name_token
                elif(new_token=="__main__"):
                    running_q=main_token
                elif(new_token=="else"):
                    running_q=else_token
                elif(new_token=="return"):
                    running_q=return_token
                elif(new_token=="and"):
                    running_q=and_token
                elif(new_token=="or"):
                    running_q=or_token
                elif(new_token=="not"):
                    running_q=not_token

        #EISAGW SE MIA LISTA POU EPISTREFETAI TO ID TOU TOKEN POU BRE8HKE,TO IDIO TO TOKEN KAI TON ARI8MO GRAMMHS AYTOU

        token_data.append(running_q)#kwdikos token
        token_data.append(new_token)#String tou token
        token_data.append(line_count)#Grammh token
        line=line_count

        print(token_data)
        return token_data



#--------------------------------------------------------------------------------------
#Pinakas Symvolwn

#Klaseis Pou aforoun Tis Ontothtes tou pinaka Symvolwn(Entities Scopes Arguments)

#--------------------------------------------------------------------------------------
#Klash twn Scopes
class Record_Scope():#Arxikopoihsh pediwn tou scope
    nesting_lvl=-2#Arxikopoiw metrhth apo dw gia na metraei swsta ta epipeda fwliasmatos
    def __init__(self):
        self.entitylist=[]#Lista me ta entities ka8e scope
        Record_Scope.nesting_lvl+=1
        self.name=""#Sos gia ka8e scope
        
#----------------------------------------------------------------------------------------
#Klash twn entities ka8e scope
class Record_Entity():
    def __init__(self):
        self.name=""#Onoma tou entity(Anhkei se oles tis kathgories)
        self.category=""#Typos tou Entity(Dld ena apo ta 4)

        #4 eidh twn Entities 
        #Se ka8e mia apo tis 4 klaseis vazw ena antikeimeno twn 4arwn klasewn
        self.var=self.Variable()#Metavlhth
        self.funct=self.Function()#Synarthsh(Ypoprogramma)
        self.param=self.Parameter()#Paramteros-orisma
        self.temp_var=self.tempVariable()#proswrinh metavlhth

    class Variable:#1o Eidos Metavlhth
        def __init__(self):
            self.offset=0#Apostash apo thn korufh ths stoivas
            #datatype:Panta Integer
    class Function:#2o Eidos Synarthsh
        def __init__(self):
            self.startQuad=0
            self.argumentlist=[]#Edw apo8hkeuw ta Arguments enos Function Entity
            self.framelength=0
            #datatype:Panta integer
    class Parameter:#3o Eidos Parametros
        def __init__(self):
            self.offset=0
            #parMode:Panta CV 
    
    class tempVariable:#4o Eidos Proswrinh Metavlhth
        def __init__(self):
            #datatype:Panta Integer
            self.offset=0
#--------------------------------------------------------------------------------
class Record_Argument():#Arxikopihsh twn pediwn tou Argument ka8e entity()
    def __init__(self):
        self.name=""#onoma
        
        self.datatype="integer"
#----------------------------------------------------------------------------
scope_lst=[]#Lista twn scopes(Arxika kenh)

#------------------------------------------Synarthseis telikoy kwdika--------------
#Gia euresh enos entity se kapoio apo ta scopes ths listas
def search_comb(entity_name):
    global scope_lst 
    scope_counter=-1

    myscope=scope_lst[scope_counter]
    
    while(True):
        for anEnt in myscope.entitylist:#Psaxnei sta scopes gia to entity
            if(anEnt.name==entity_name):
                return(myscope,anEnt)#An vre8ei epistrofh
        scope_counter=scope_counter-1
        if(abs(scope_counter)>len(scope_lst)):#Gia na mhn exw 8emata me to indexing ths listas scopes
            break
        myscope=scope_lst[scope_counter]
    print("Entity name:"+str(entity_name)+" Not found in any scope\n")
    
    exit()#An den vre8ei to zhtoumeno entity exodos apo thn synarthsh

#-----------------------------------------------------Synarthseis telikou--------------
def loadvr(v,r):#Sel 25 fortwnei metavlhth v ston kataxwrhth r
    global final_file
    global scope_lst
    
    #Periptwseis ths loadvr:

    if v.isdigit():#An v einai sta8era(Elegxos me isdigit)
        final_file.write("li "+str(r)+","+str(v)+"\n")
    
    else:#An v den einai sta8era(Einai dhladh ka8olikh h local metavlhth)
        (curr_scope,curr_entity)=search_comb(v)#Gia euresh metavlhths v sta scopes tou pinaka symvolwn

        #An nesting_lvl==0 tote ka8olikh metavlhth sto main programma(Eite variable eite temp_variable)
        #gp(glob pointer) global metavlhth
        if(curr_scope.nesting_lvl==0 and curr_entity.category=="Variable"):
            final_file.write("lw "+str(r)+",-"+str(curr_entity.var.offset)+"(gp)"+"\n")
        
        elif(curr_scope.nesting_lvl==0 and curr_entity.category=="Temp_variable"):
            final_file.write("lw "+str(r)+",-"+str(curr_entity.temp_var.offset)+"(gp)"+"\n")

        #An v einai topikh metavlhth vrisketai dld sto teleutaio scope ths listas(Sel 28) 3 periprtwseis(variable,parameter,temp_var)
        #sp(stack pointer) local metavlhth
        elif(curr_scope.nesting_lvl==scope_lst[-1].nesting_lvl and curr_entity.category=="Variable"):#An v local metavlhth
            final_file.write("lw "+str(r)+",-"+str(curr_entity.var.offset)+"(sp)"+"\n")
        
        elif(curr_scope.nesting_lvl==scope_lst[-1].nesting_lvl and curr_entity.category=="Parameter"):#An v local paramteros
            final_file.write("lw "+str(r)+",-"+str(curr_entity.param.offset)+"(sp)"+"\n")

        elif(curr_scope.nesting_lvl==scope_lst[-1].nesting_lvl and curr_entity.category=="Temp_variable"):#An v local-Temp metavlhth
            final_file.write("lw "+str(r)+",-"+str(curr_entity.temp_var.offset)+"(sp)"+"\n")
#------------------------------------------------------------------------------------------

def storerv(r,v):#Sel 33 Metafora data apo ton r kataxwrhth sthn stoiva(metavlhth v)
    global final_file
    global scope_lst

    (curr_scope,curr_entity)=search_comb(v)#Psaxnw thn metavlhth v sta scopes tou pinaka simvolwn

    #An metavlhth vrisketai sto main programma dld einai ka8olikh(Sel 34)
    if(curr_scope.nesting_lvl==0 and curr_entity.category=="Variable"):
        final_file.write("sw "+str(r)+",-"+str(curr_entity.var.offset)+"(gp)"+"\n")
    
    elif(curr_scope.nesting_lvl==0 and curr_entity.category=="Temp_variable"):
        final_file.write("sw "+str(r)+",-"+str(curr_entity.temp_var.offset)+"(gp)"+"\n")
    
    #An exw topikh metavlhth vrisketai sto trexwn scope 3 periptwseis(sel 35)
    elif(curr_scope.nesting_lvl==scope_lst[-1].nesting_lvl and curr_entity.category=="Variable"):
        final_file.write("sw "+str(r)+",-"+str(curr_entity.var.offset)+"(sp)"+"\n")
    
    elif(curr_scope.nesting_lvl==scope_lst[-1].nesting_lvl and curr_entity.category=="Parameter"):
        final_file("sw "+str(r)+",-"+str(curr_entity.param.offset)+"(sp)"+"\n")

    elif(curr_scope.nesting_lvl==scope_lst[-1].nesting_lvl and curr_entity.category=="Temp_variable"):
        final_file.write("sw "+str(r)+",-"+str(curr_entity.temp_var.offset)+"(sp)"+"\n")

relop_lst=["==","!=",">","<",">=","<="]#Lista telestwn sygkrishs
numOp_lst=["+","-","*","//"]#Lista ari8mhtikwn telestwn

def final_code(final_file):#Synarthsh pou paragei T.K 
    
    global scope_lst
    global lst_total_quads
    global relop_lst
    global numOp_lst

    for i in range(0,len(lst_total_quads)):#Me bash tis 4ades(Listas endiamesou) paragetai o telikos kwdikas
        final_file.write("label"+str(lst_total_quads[i][0])+":"+"\n")#Gia na parw ari8mo 4adas gia thn opoia paragetai telikos kwdikas
        
        #jump, "_", "_", label (4ada endiamesou)Sel 38
        if(lst_total_quads[i][1]=="jump"):#Sel 38
            final_file.write("j label"+str(lst_total_quads[i][4])+"\n")

        #relop(Telestes sygkrishs) 
        #Basizomai EDW:relop(?),x,y,z (4ada)(Sel 38)
        if(lst_total_quads[i][1] in relop_lst):

            if(lst_total_quads[i][1] == "=="):#Sel 38 beq(==)
                loadvr(lst_total_quads[i][2],"t1")#loadvr(x,t1)
                loadvr(lst_total_quads[i][3],"t2")#loadvr(y,t2)
                final_file.write("beq,t1,t2,label"+str(lst_total_quads[i][4])+"\n")#Sel 13 branch(?),t1,t2,z
        
            elif(lst_total_quads[i][1] == "!="):#Sel 38 bne(!=)
                loadvr(lst_total_quads[i][2],"t1")#loadvr(x,t1)
                loadvr(lst_total_quads[i][3],"t2")#loadvr(y,t2)
                final_file.write("bne,t1,t2,label"+str(lst_total_quads[i][4])+"\n")#Sel 13 branch(?),t1,t2,z

            elif(lst_total_quads[i][1] == ">"):#Sel 38 bgt(>)
                loadvr(lst_total_quads[i][2],"t1")#loadvr(x,t1)
                loadvr(lst_total_quads[i][3],"t2")#loadvr(y,t2)
                final_file.write("bgt,t1,t2,label"+str(lst_total_quads[i][4])+"\n")#Sel 13 branch(?),t1,t2,z

            elif(lst_total_quads[i][1] == "<"):#Sel 38 blt(<)
                loadvr(lst_total_quads[i][2],"t1")#loadvr(x,t1)
                loadvr(lst_total_quads[i][3],"t2")#loadvr(y,t2)
                final_file.write("blt,t1,t2,label"+str(lst_total_quads[i][4])+"\n")#Sel 13 branch(?),t1,t2,z
        
            elif(lst_total_quads[i][1] == ">="):#Sel 38 bge(>=)
                loadvr(lst_total_quads[i][2],"t1")#loadvr(x,t1)
                loadvr(lst_total_quads[i][3],"t2")#loadvr(y,t2)
                final_file.write("bge,t1,t2,label"+str(lst_total_quads[i][4])+"\n")#Sel 13 branch(?),t1,t2,z

            elif(lst_total_quads[i][1] == "<="):#Sel 38 ble(<=)
                loadvr(lst_total_quads[i][2],"t1")#loadvr(x,t1)
                loadvr(lst_total_quads[i][3],"t2")#loadvr(y,t2)
                final_file.write("ble,t1,t2,label"+str(lst_total_quads[i][4])+"\n")#Sel 13 branch(?),t1,t2,z

        #:=, x, "_", z 4ada ekxwrhshs(Sel 39)
        elif(lst_total_quads[i][1] == ":="):#Sel 39 
            loadvr(lst_total_quads[i][2],"t1")#loadvr(x,t1)
            storerv("t1",lst_total_quads[i][4])#storerv(t1,z)
        
        
        #op x,y,z 4ada ari8mhtikwn telestwn op:+,-,*,//(Sel 40)
        elif(lst_total_quads[i][1] in numOp_lst):

            if(lst_total_quads[i][1] == "+"):#Sel 40 add(+)
                loadvr(lst_total_quads[i][2],"t1")#loadvr(x,t1)
                loadvr(lst_total_quads[i][3],"t2")#loadvr(y,t2)
                final_file.write("add,t1,t1,t2\n")#op t1,t1,t2 
                storerv("t1",lst_total_quads[i][4])#storerv(t1,z)
        
            elif(lst_total_quads[i][1] == "-"):#Sel 40 sub(-)
                loadvr(lst_total_quads[i][2],"t1")#loadvr(x,t1)
                loadvr(lst_total_quads[i][3],"t2")#loadvr(y,t2)
                final_file.write("sub,t1,t1,t2\n")#op t1,t1,t2
                storerv("t1",lst_total_quads[i][4])#storerv(t1,z)
        
            elif(lst_total_quads[i][1] == "*"):#Sel 40 mul(*)
                loadvr(lst_total_quads[i][2],"t1")#loadvr(x,t1)
                loadvr(lst_total_quads[i][3],"t2")#loadvr(y,t2)
                final_file.write("mul,t1,t1,t2\n")#op t1,t1,t2
                storerv("t1",lst_total_quads[i][4])#storerv(t1,z)

            elif(lst_total_quads[i][1] == "//"):#Sel 40 div(//)
                loadvr(lst_total_quads[i][2],"t1")#loadvr(x,t1)
                loadvr(lst_total_quads[i][3],"t2")#loadvr(y,t2)
                final_file.write("div,t1,t1,t2\n")#op t1,t1,t2 
                storerv("t1",lst_total_quads[i][4])#storerv(t1,z)
        
        

        #sel 61 sthn arxh ka8e sunarthshs ennoei to begin_block(Plus den eimai sthn main synarthsh)
        elif(lst_total_quads[i][1] =="begin_block" and scope_lst[-1].nesting_lvl!=0):
            final_file.write("sw ra,(sp)\n")
        
        #sel 61 sto telos ka8e synarthshs(Dld anaferetai sto end_block)...Omoiws me prin
        elif(lst_total_quads[i][1] =="end_block" and scope_lst[-1].nesting_lvl!=0):
            final_file.write("lw ra,(sp)\n")
            final_file.write("jr ra\n")
        
        
        

        #Exodos dedomenwn(Sel 15)
        #Basizomai sthn 4ada exodou dedomenwn out,<Var_name>,_,_
        elif(lst_total_quads[i][1]=="out"):
            loadvr(lst_total_quads[i][2],"t1")#Gia na fortw8ei ston kataxwrhth t1 h metavlhth(<Var_name>)
            final_file.write("mv a0,t1\n")#Epeita me xrhsh mv metaferw thn time tou t1 ston kataxwrhth a0
            #Me vash sel 15
            final_file.write("li a7,1\n")
            final_file.write("ecall\n")

        #sel 17-18 Termatismos programmatos(exit) periptwsh tou halt
        elif(lst_total_quads[i][1]=="halt"):
            final_file.write("li a0,0\n")
            final_file.write("li a7,93\n")
            final_file.write("ecall\n")


    final_file.write("\n")
    lst_total_quads=[]#H lista twn 4adwn epanarxikopoihtai wste na mhn synypologizetai o T.K twn prohgoumenwn 4adwn endiamesou kwdika
        

        
#------------------------------------------------------------------------------------
def get_offset():#Upologizei to offset eite entity parametrou eite entity metavlhths eite temp_metav
    global scope_lst

    offset_counter=0#Arxikopoihsh sto 0

    if((scope_lst[-1].entitylist)!=[]):#An uparxei dia8esimo entity sthn lista tou panw panw scope
        for current_entity in (scope_lst[-1].entitylist):
            if(current_entity.category=="Variable" or current_entity.category=="Temp_variable" or current_entity.category=="Parameter"):#Elegxos kathgorias entity
                offset_counter=offset_counter+1
    current_offset=(offset_counter*4)+12#Ksekinaei apo 12 kai auxanetai kata 4 se ka8e ena apo tis parapanw kathgories pou vriskw

    return current_offset



#Ylopoihsh ths new_scope me8odou (Dhmiourgei ena neo Scope)
def new_scope(name):
    global nesting_lvl
    global scope_lst
    
    aScope=Record_Scope()
    aScope.name=name#Dinw Onoma sto scope
    
    if(scope_lst==[]):#An h lista arxika kenh tote to panw scope 8a exei 0 epipedo fwliasmatos
        aScope.nesting_lvl=0
    else:
        aScope.nesting_lvl=len(scope_lst)+1-1#An den einai 0 8a auxh8ei kata 1
        
    scope_lst.append(aScope)#Bazw trexwn scope sthn korufh ths listas

#--------------------------------------------------------------------------------------
#Diagrafh tou panw panw scope
def delete_scope():
    global scope_lst

    del scope_lst[-1]
    if(len(scope_lst)<1):#Elegxos an lista scope katalhxei kenh
        print("Empty List No Scopes found")

#----------------------------------------------------------------------------------------
#Pros8etei entity sto Teleutaio scope ths listas
def new_entity(running_entity):
    global scope_lst

    upper_scope=scope_lst[len(scope_lst)-1]
    upper_scope.entitylist.append(running_entity)
#------------------------------------------------------------------------------------------
#Pros8etei Arguments sto teleutaio entity tou panw panw scope 
def new_argument(running_arg):
    global scope_lst
    upper_scope=scope_lst[len(scope_lst)-1]#pairnw panw panw scope(Teleutaio listas)
    #Paw sto teleutaio tou entity kai pros8etw sthn arg_list ta orismata ths synarthshs pou diavasthke
    upper_scope.entitylist[-1].funct.argumentlist.append(running_arg)

#------------------------------------------------------------------------------------------
def add_parameters():#Metatrepei ta arguments synarthsewn-entities se entities sto akrivws panw scope apo to trexwn(Panw-panw)scope
    global scope_lst
    penultimate_scope=scope_lst[len(scope_lst)-2]#Pairnw to proteleuatio scope ths listas
    for anArg in penultimate_scope.entitylist[-1].funct.argumentlist:#Diatrexw ola ta arguments tou teleutaiou entity tou proteleutaiou scope
        anEnt=Record_Entity()
        anEnt.name=anArg.name#Upopshfio entity pairnei onoma tou argument 
        anEnt.param.offset=get_offset()
        anEnt.category="Parameter"
        new_entity(anEnt)#Ftiaxnw ta arguments ws entity sto panw panw scope


#-----------------------------------------------------------------------------------------------------
board_counter=0#Metraei pli8os ananewsewn tou pinaka symvolwn

def print_array_symbol(symbol_file):#Grafei se arxeio ton pinaka symvolwn(Scopes entities kai arguments an ena entity einai synarthsh)
    global scope_lst
    global board_counter

    scope_counter=-1
    
    board_counter=board_counter+1
    symbol_file.write("-----------------Board NO"+str(board_counter)+"--------------------\n")
    

    myScope=scope_lst[scope_counter]#Ksekinaei na typwnei entities apo to panw panw scope pros ta katw
    
    while(True):
        symbol_file.write("\n")
        symbol_file.write("Scope name:"+myScope.name+"\nNesting_lvl:"+str(myScope.nesting_lvl)+"\n")
        symbol_file.write("\n")
        symbol_file.write("Scope Entities\n")
        for anEnt in myScope.entitylist:#Diatrexw lista apo entities kai xexwrizw thn kathgoria
            if(anEnt.category=="Variable"):#An entity einai metavlhth
                symbol_file.write("\tEntity name:"+anEnt.name+"\t Entity category:"+anEnt.category+"\t"+"Variable offset:"+str(anEnt.var.offset)+"\n")

            elif(anEnt.category=="Function"):#An entity einai synarthsh
                symbol_file.write("\tEntity name:"+anEnt.name+"\t Entity category:"+anEnt.category+"\n")
                symbol_file.write("\n")
                if(anEnt.funct.argumentlist==[]):#Elegxos an synarthsh-entity exei arguments
                    symbol_file.write("N/A arguments for "+anEnt.name+"\n\n")
                else:
                    symbol_file.write("Arguments of "+anEnt.name+" Function"+"\n")
                for myarg in anEnt.funct.argumentlist:#Gia na parw ta arguments enos entity p einai synarthsh
                    symbol_file.write("Argument name:"+myarg.name+"\n")
                    symbol_file.write("Argument datatype:"+myarg.datatype+"\n")
                    if(anEnt.funct.argumentlist==[]):
                        symbol_file.write("End of Args\n\n")
                    
                    symbol_file.write("\n")

            elif(anEnt.category=="Parameter"):#An to entity einai parametros
                symbol_file.write("\tEntity name:"+anEnt.name+"\t Entity category:"+anEnt.category+"\t Parameter offset:"+str(anEnt.param.offset)+"\n")

            elif(anEnt.category=="Temp_variable"):#AN to entity einia proswrinh metavlhth
                symbol_file.write("\tEntity name:"+anEnt.name+"\t Entity category:"+anEnt.category+"\t"+"Temp variable offset:"+str(anEnt.temp_var.offset)+"\n")
                
            
            
        
        scope_counter=scope_counter-1#Meiwnw to count wste na paw sto amesws prohgoumeno scope
        if(abs(scope_counter)>len(scope_lst)):#Prokeimenou na mhn kseperasw to range ths listas twn scopes opws proxwraw na vrw ka8e fora sto prohgoumeno scope
            break
        
        myScope=scope_lst[scope_counter]#Proxwraei na typwsei entities sto amesws prohgoumeno Scope apo auto sto telos ths listas
    

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------
#SUNARTHSEIS ENDIAMESOU KWDIKA

#global lst_total_quads#TO SBHNW
quad_counter=1#ARI8MOS THS EPOMENHS TETRADAS
lst_total_quads=[]#LISTA POU PERIEXEI OLES TIS TETRADES(LISTES TETRADWN)

new_lst_of_quads=[]#Arxikopoihshs neas listas gia 4ades endimanesou(Sundesh me T.K)

def nextQuad():#EPISTREFEI TON ARI8MO THS EPOMENHS TETRADAS
    global quad_counter
    return quad_counter

def genQuad(op,x,y,z):#DHMIOURGEI THN EPOMENH TETRADA
    global quad_counter
    global lst_total_quads
    global new_lst_of_quads

    lst=[]#LISTA POU APO8hKEUETAI H EPOMENH TETRADA

    lst.append(nextQuad())#PROSDIORIZEI TON ARI8MO THS TETRADAS

    quad_counter+=1#AUXANETAI O ARI8MOS TETRADAS KATA 1 WSTE NA PROXWRHSW STHN EPOMENH TETRADA

    #EISAGONTAI OI TETRADES STHN LISTA
    lst.append(op)
    lst.append(x)
    lst.append(y)
    lst.append(z)

    lst_total_quads.append(lst)#Trexousa tetrada eisagetai sthn synolikh lista tetradwn


    new_lst_of_quads.append(lst)#Eisagwgh 4adwn sthn nea lista

    return lst



i=1#ARI8MOS TREXOUSAS METAVLHTHS

def newTemp():#DHMIOURGEI MIA NEA PROSWRINH METAVLHTH THN OPOIA KAI EPISTREFEI
    global i 

    t="%"
    s=str(i)
    runningTemp=t+s#GIA NA PARW THN TREXOYSA PROSWRINH METAVLHTH
    i+=1#GIA NA PROXWRHSW STHN EPOMENH PROSWRINH METABLHTH

    myentity=Record_Entity()#Proswrines metavlhtes 8ewrountai entities
    myentity.name=runningTemp
    myentity.category="Temp_variable"
    myentity.temp_var.offset=get_offset()

    new_entity(myentity)#Paragw neo entity temp_var opou xreiazetai sto arxeio eisodou

    return runningTemp

def emptyList():#Dhmiourgei mia kenh lista etiketwn 4adwn
    Emptylst=[]

    return Emptylst


def makeList(x):#Dhmiourgei mia lista etiketwn 4adwn pou periexei mono to x
    makelst=[]
    makelst.append(x)#Eisagw sthn lista mono to stoixeio x

    return makelst

def merge(list1,list2):#Dhmiourgei mia lista etiketwn 4adwn apo thn synenwsh twn listwn list1,list2
    merged_lst=[]#Nea kenh lista
    merged_lst+=list1+list2

    return merged_lst

def backPatch(list,z):#H Lista list apoteleitai apo deiktes se 4ades twn opoiwn to teleutaio teloumeno den einai symplhrwmeno
#Backpatch episkeftetai mia mia tis tetrades kai tis sumplhrwnei me thn etiketa z
    global lst_total_quads
    
    for i in range(0,len(list)):#Arxika diatrexw thn lista me tous deiktes
        for j in range(0,len(lst_total_quads)):#Epeita diatrexw thn lista pou periexei oles tis 4ades
            if(list[i]==lst_total_quads[j][0]):#ELEGXOS An o trexwn deikths einai isos me ton deikth pou prosdiorizei thn tetrada kai an to 5o stoixeio ths tetradas einai keno
                lst_total_quads[j][4]=z#ana8etw to keno stoixeio iso me z 
                break#Bgainw apo thn eswterikh epanalhpsh giati brhka to stoixeio pou h8ela
#--------------------------------------------------------------------------------------------------------------------------------------------------





#---------------------------------------------------------------------------------------------------------------------------------------------------------------------
#EDW KSEKINAEI O SYNTAKTIKOS ANALUTHS
#BASIZOMENOI STOUS KANONES GRAMMATIKHS THS CutePY Ka8ws KAI STON LEKTIKO ANALUTH ELEGXOUME AN EINAI SYNTAKTIKA OR8O ENA PROGRAMMA CutePy
#METATREPSAME KA8E KANONA GRAMMATIKHS SE SYNARTHSH OPOU O KA8E KANONAS ANAFEREI PWS PREPEI ENA PROGRAMMA NA EINAI SWSTA SYNTASSOMENO
    
def syntax_anal():
       global line
       global get_lexical
       get_lexical=lex_anal()
       line=get_lexical[2]
        

       def startRule():
            new_scope("main")#Gia thn main pou kalountai
            def_main_part()
            call_main_part()


       def def_main_part():
            global get_lexical
            
            def_main_function()
            while(get_lexical[0]==def_token):
                 def_main_function()



       def def_main_function():
            global line 
            global get_lexical
                
            if(get_lexical[0]==def_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                        
                    if(get_lexical[0]==id_token):
                            name=get_lexical[1]
                            get_lexical=lex_anal()
                            
                            line=get_lexical[2]

                            current_entity=Record_Entity()#Onoma ths synarthshs einai entity tupou Synarthshs
                            current_entity.name=name
                            current_entity.category="Function"
                            
                            #Ftiaxnw entity me to onoma ths synarthshs opws epishs kai neo scope
                            new_entity(current_entity)
                            new_scope(name)

                            if(get_lexical[0]==left_parenthesi_token):
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]
                        
                                    if(get_lexical[0]==right_parenthesi_token):
                                            get_lexical=lex_anal()
                                            line=get_lexical[2]
                                                
                                            if(get_lexical[0]==upperLowerDot_token):
                                                    get_lexical=lex_anal()
                                                    line=get_lexical[2]

                                
                                                    if(get_lexical[0]==left_agkistro_token):
                                                        get_lexical=lex_anal()
                                                        line=get_lexical[2]
                                                          
                                                        declarations()
                                                        while(get_lexical[0]==def_token):
                                                            def_function()
                                                        
                                                        genQuad("begin_block",name,"_","_")#Gia thn ekkinhsh ths main synarthshs
                                                        statements()
                                                        genQuad("end_block",name,"_","_")#Gia to kleisimo ths main synarthshs

                                                        print_array_symbol(symbol_file)
                                                        final_code(final_file)
                                                        delete_scope()
                                                        
                                                        

                                                        
                                                          
                                                        if(get_lexical[0]==right_agkistro_token):
                                                            get_lexical=lex_anal()
                                                            line=get_lexical[2]
                                                        else:
                                                            print("ERROR:STHN def_main_function LEIPEI '#}' IN LINE:",line)
                                                            exit()
                                                    else:
                                                        print("ERROR:STHN def_main_function LEIPEI #{ IN LINE:",line)
                                                        exit()
                                            else:
                                                print("ERROR:STHN def_main_function LEIPEI ':' META APO () IN LINE:",line)
                                                exit()
                                    else:
                                        print("ERROR:STHN def_main_function LEIPEI ')' IN LINE:",line)
                                        exit()
                            else:
                                print("ERROR:STHN def_main_function LEIPEI '(' IN LINE:",line)
                                exit()

                    else:
                        print("ERROR:STHN def_main_function LEIPEI ONOMA IN LINE:",line)
                        exit()
            else:
                print("ERROR:STHN def main_function LEIPEI TO def STIN ARXI TOU PROGRAMMATOS IN LINE:",line)
                exit()
                        
                        

       def def_function():
            global line 
            global get_lexical
                
            if(get_lexical[0]==def_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                        
                    if(get_lexical[0]==id_token):
                            name=get_lexical[1]
                            get_lexical=lex_anal()
                            line=get_lexical[2]

                            current_entity=Record_Entity()
                            current_entity.name=name
                            current_entity.category="Function"
                            new_entity(current_entity)#Dhmiourgeitai ena neo entity me vash to id_token ths synarthshs

                            if(get_lexical[0]==left_parenthesi_token):
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]

                                    idList(0)#flag=0 dioti petyxa parametro meta thn arist paren8esh
                        
                                    if(get_lexical[0]==right_parenthesi_token):
                                            get_lexical=lex_anal()
                                            line=get_lexical[2]
                                                
                                            if(get_lexical[0]==upperLowerDot_token):
                                                    get_lexical=lex_anal()
                                                    line=get_lexical[2]
                                
                                                    if(get_lexical[0]==left_agkistro_token):
                                                        get_lexical=lex_anal()
                                                        line=get_lexical[2]

                                                        new_scope(name)#Paragei ena neo scope me bash to name tou id_token
                                                        
                                                        add_parameters()#Metatrepei arguments mias synarthshs se entities(tou panw-panw scope)
                                                          
                                                        declarations()
                                                        while(get_lexical[0]==def_token):
                                                            def_function()
                                                        
                                                        genQuad("begin_block",name,"_","_")#Ekkinhsh synarthshs
                                                        statements()#Block
                                                        genQuad("end_block",name,"_","_")#Kleisimo synarthshs

                                                        print_array_symbol(symbol_file)
                                                        final_code(final_file)
                                                        delete_scope()
                                                        

                                                        
                                                          
                                                        if(get_lexical[0]==right_agkistro_token):
                                                            get_lexical=lex_anal()
                                                            line=get_lexical[2]
                                                        else:
                                                            print("ERROR:STHN def_function LEIPEI '#}' IN LINE:",line)
                                                            exit()
                                                    else:
                                                        print("ERROR:STHN def_function LEIPEI '#{' IN LINE:",line)
                                                        exit()
                                            else:
                                                print("ERROR:STHN def_function LEIPEI ':' META APO () IN LINE:",line)
                                                exit()
                                    else:
                                        print("ERROR:STHN def_function LEIPEI ')' IN LINE:",line)
                                        exit()
                            else:
                                print("ERROR:STHN def_function LEIPEI '(' IN LINE:",line)
                                exit()

                    else:
                        print("ERROR:STHN def_function LEIPEI ONOMA THS SYNARTHSHS IN LINE:",line)
                        exit()
            else:
                print("ERROR:STHN def_function LEIPEI TO def STIN ARXH TOU KWDIKA IN LINE:",line)
                exit()
                
                
                
    

       def declarations():
            global get_lexical
            
            while(get_lexical[0]==declare_token):
                 declaration_line()

       def declaration_line():
            global get_lexical 
                
            if(get_lexical[0]==declare_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    idList(1)#Dhlwsh metavlhths


       def idList(flag):
            global line 
            global get_lexical
 
            if(get_lexical[0]==id_token):
                    name=get_lexical[1]
                    get_lexical=lex_anal()
                    line=get_lexical[2]

                    if(flag==1):#An to flag exei thn timh 1 tote exoume dhlwsh metavlhths
                        anEnt=Record_Entity()
                        anEnt.name=name
                        anEnt.category="Variable"
                        anEnt.var.offset=get_offset()
                        new_entity(anEnt)#Entity pou mphke sthn lista einai metavlhth
                        

                    else:#An to flag exei timh 0 tote exoume dhlwsh parametrou synarthshs
                        anArg=Record_Argument()
                        anArg.name=name
                        new_argument(anArg)

                        
                    while(get_lexical[0]==koma_token):
                            get_lexical=lex_anal()
                            line=get_lexical[2]
                                
                            if(get_lexical[0]==id_token):
                                    name=get_lexical[1]
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]

                                    if(flag==1):#Synantaw entity typou metavlhths
                                        anEnt=Record_Entity()
                                        anEnt.name=name
                                        anEnt.var.offset=get_offset()
                                        anEnt.category="Variable"
                                        new_entity(anEnt)
                                        
                                    
                                    else:#Synantaw entity typou parametou(Dld argument mias synarthshs)
                                        anArg=Record_Argument()
                                        anArg.name=name
                                        new_argument(anArg)
                                        
                            else:
                                print("ERROR:STHN idList LEIPEI LEXH META APO KOMA IN LINE:", line)
                                exit()



       def statement():
           global line 
           global get_lexical

           if(get_lexical[0]==id_token or get_lexical[0]==print_token or get_lexical[0]==return_token):
                
                simple_statement()
           
           elif(get_lexical[0]==if_token or get_lexical[0]==while_token):
                structured_statement()

           else:

                print("ERROR:STHN statement YPARXEI LA8OS STATEMENT IN LINE:", line)
                exit()


       def statements():
           global get_lexical

           statement()
           
           while(get_lexical[0]==id_token or get_lexical[0]==print_token or get_lexical[0]==return_token or get_lexical[0]==if_token or get_lexical[0]==while_token):
               
            statement()

        
       def simple_statement():
           global get_lexical
           if(get_lexical[0]==id_token):
                
                assignStat()
           
           elif(get_lexical[0]==print_token):
                printStat()
           
           elif(get_lexical[0]==return_token):
                returnStat()
        
        
       def structured_statement():
           global get_lexical

           if(get_lexical[0]==if_token):
               
               ifStat()
           
           elif(get_lexical[0]==while_token):
                
                whileStat()

        
       def assignStat():#Sel 57 (Input)
            global get_lexical
            global line
                
            if(get_lexical[0]==id_token):
                    id_place=get_lexical[1]#Krataw to id pou vrhke o syntaktikos wste na to valw meta sto input kai sthn ekxwrhsh
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                        
                    if(get_lexical[0]==assignment_token):
                            get_lexical=lex_anal()
                            line=get_lexical[2]
                                
                            if(get_lexical[0]==int_token):
                                get_lexical=lex_anal()
                                line=get_lexical[2]
                                
                                    
                                if(get_lexical[0]==left_parenthesi_token):
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]

                                    if(get_lexical[0]==input_token):
                                        get_lexical=lex_anal()
                                        line=get_lexical[2]
                                        #Edw kaleitai to P1(Eisodou) sel 57
                                        genQuad("inp",id_place,"_","_")

                                        if(get_lexical[0]==left_parenthesi_token):
                                            get_lexical=lex_anal()
                                            line=get_lexical[2]
                                                
                                            if(get_lexical[0]==right_parenthesi_token):
                                                get_lexical=lex_anal()
                                                line=get_lexical[2]
                                
                                                if(get_lexical[0]==right_parenthesi_token):
                                                    get_lexical=lex_anal()
                                                    line=get_lexical[2]
                                                          
                                                          
                                                    if(get_lexical[0]==erwthmatiko_token):
                                                        get_lexical=lex_anal()
                                                        line=get_lexical[2]

                                                    else:
                                                        print("ERROR:STHN assignStat LEIPEI ';' IN LINE:",line)
                                                        exit()
                                                else:
                                                    print("ERROR:STHN assignStat LEIPEI ')' IN LINE:",line)
                                                    exit()
                                            else:
                                                print("ERROR:STHN assignStat LEIPEI ')' IN LINE:",line)
                                                exit()
                                        else:
                                            print("ERROR:STHN assignStat LEIPEI '(' IN LINE:",line)
                                            exit()
                                    else:
                                        print("ERROR:STHN assignStat LEIPEI TO INPUT IN LINE:",line)
                                        exit()
                                else:
                                    print("ERROR:STHN assignStat LEIPEI '(' IN LINE:",line)
                                    exit()
                                
                            else:
                                #Edw kaleitai to expression kata ton kanona ana8eshs
                                #Me bash synataktiko sthn else isxuei id:=
                                E_place=expression()
                                #Edw kaleitai to P1 Sel 37(Assignment) Meta to expression
                                genQuad(":=",E_place,"_",id_place)
                                if(get_lexical[0]==erwthmatiko_token):
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]
                                else:
                                    print("ERROR:STHN assignStat LEIPEI ';' META TO expression IN LINE:",line)
                                    exit()

                    else:
                        print("ERROR:STHN assignStat LEIPEI '=' META APO IDENTIFIER IN LINE:", line)
                        exit() 
            else:
                print("ERROR:STHN assignStat DEN BRE8HKE IDENTIFIER IN LINE:",line)
                exit()
        
        
       def printStat():
            global get_lexical
            global line
                
            if(get_lexical[0]==print_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]

                    if(get_lexical[0]==left_parenthesi_token):
                            get_lexical=lex_anal()
                            line=get_lexical[2]
                            #Edw kaleitai to E(expression)tou print  
                            E_place=expression()
                            #Edw kaleitai to P2 tou print 
                            
                            if(get_lexical[0]==right_parenthesi_token):
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]
                                    genQuad("out",E_place,"_","_")#ALLIWS MPAINEI KATW APO TO PROHGOUMENO SXOLIO
                                    if(get_lexical[0]==erwthmatiko_token):
                                        get_lexical=lex_anal()
                                        line=get_lexical[2]

                                    else:
                                        print("ERROR:STHN printStat LEIPEI ';' META APO expression IN LINE:",line)
                                        exit()
                            else:
                                print("ERROR:STHN printStat LEIPEI ')' META APO expression IN LINE:",line)
                                exit()
                    else:
                        print("ERROR:STHN printStat LEIPEI '(' IN LINE:", line)
                        exit()

            else:
                print("ERROR:STHN printStat LEIPEI H LEXH PRINT IN LINE:",line)
                exit()

        
        
       def returnStat():#Sel 36
            global get_lexical
            global line
                
            if(get_lexical[0]==return_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]

                    if(get_lexical[0]==left_parenthesi_token):
                            get_lexical=lex_anal()
                            line=get_lexical[2]
                            #Edw kaleitai to expression(E_place) tou returnStat efoson eida return_token
                            E_place=expression()
                            #Edw kaleitai to P1
                            

                            if(get_lexical[0]==right_parenthesi_token):
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]
                                    genQuad("retv",E_place,"_","_")#ALLIWS KATW APO TO PROHGOUMENO SXOLIO
                                    if(get_lexical[0]==erwthmatiko_token):
                                        get_lexical=lex_anal()
                                        line=get_lexical[2]
                                    else:
                                        print("ERROR:STHN returnStat LEIPEI ';' META APO EXPRESSION IN LINE:",line)
                                        exit()
                            else:
                                print("ERROR:STHN returnStat LEIPEI ')' IN LINE:",line)
                                exit()
                    else:
                        print("ERROR:STHN returnStat LEIPEI '(' IN LINE:", line)
                        exit()

            else:
                print("ERROR:STHN returnStat LEIPEI H LEXH return IN LINE:",line)
                exit()


       
       def ifStat():
            global get_lexical
            global line
            if(get_lexical[0]==if_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                        
                    if(get_lexical[0]==left_parenthesi_token):
                            get_lexical=lex_anal()
                            line=get_lexical[2]

                            cond=condition()#B Dld condition
                            
                                
                            if(get_lexical[0]==right_parenthesi_token):
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]
                                    backPatch(cond[0],nextQuad())#p1 sel 51

                                    if(get_lexical[0]==upperLowerDot_token):
                                            get_lexical=lex_anal()
                                            line=get_lexical[2]
                                             
                                            if(get_lexical[0]==left_agkistro_token):
                                                    get_lexical=lex_anal()
                                                    line=get_lexical[2]
                                                    
                                                    statements()#S1
                                                    #Edw ektelw to p2 sel 51
                                                    ifList=makeList(nextQuad())
                                                    genQuad("jump","_","_","_")
                                                    backPatch(cond[1],nextQuad())
                                                   
                                                    if(get_lexical[0]==right_agkistro_token):
                                                        get_lexical=lex_anal()
                                                        line=get_lexical[2]
                                                   
                                                    else:
                                                        print("ERROR:STHN ifStat LEIPEI '#}' META APO TA IF-statements. IN LINE:",line)
                                                        exit()
                                            else:

                                                statement()#s1
                                                #P2 sel 51
                                                ifList=makeList(nextQuad())
                                                genQuad("jump","_","_","_")
                                                backPatch(cond[1],nextQuad())

                                            if(get_lexical[0]==else_token):
                                                get_lexical=lex_anal()
                                                line=get_lexical[2]
                                             
                                                if(get_lexical[0]==upperLowerDot_token):
                                                    get_lexical=lex_anal()
                                                    line=get_lexical[2]
                                                    
                                                    if(get_lexical[0]==left_agkistro_token):
                                                        get_lexical=lex_anal()
                                                        line=get_lexical[2]
                                                    
                                                        statements()#s2
                                                        backPatch(ifList,nextQuad())#p3 sel 51
                                                          
                                                        if(get_lexical[0]==right_agkistro_token):
                                                            get_lexical=lex_anal()
                                                              
                                                            line=get_lexical[2]
                                                        
                                                        else:
                                                            print("ERROR:STHN ifStat LEIPEI '#}' META APO TO IF IN LINE:",line)
                                                            exit()
                                                    else:
                                                        statement()
                                                        backPatch(ifList,nextQuad())#P3 sel 51

                                                else:
                                                    print("ERROR:STHN ifStat LEIPEI ':' META APO ELSE  IN LINE:",line)
                                                    exit()
                                            else:
                                                backPatch(ifList,nextQuad())#p3 Sel 51
                                    else:
                                        print("ERROR:STHN ifStat LEIPEI ':' META APO conditions THS IF IN LINE:",line)
                                        exit()
                                  
                            else:
                                print("ERROR:STHN ifStat LEIPEI ')' META APO SUN8HKES IF IN LINE:", line)
                                exit()
                    else:
                        print("ERROR:STHN ifStat LEIPEI '(' PRIN APO SUN8HKES IF IN LINE:", line)
                        exit()
            else:
                print("ERROR:STHN ifStat LEIPEI TO 'if' IN LINE:",line)
                exit()
                

        
       def whileStat():#Sel 42 (Domh while)
            global get_lexical
            global line

            if(get_lexical[0]==while_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    Bquad=nextQuad()#Edw kaleitai to P1 Eida prin while
                        
                    if(get_lexical[0]==left_parenthesi_token):
                            get_lexical=lex_anal()
                            line=get_lexical[2]
                            
                            cond=condition()#Krataw sun8hkh se proswrinh metavlhth
                            
                                
                            if(get_lexical[0]==right_parenthesi_token):
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]
                                    backPatch(cond[0],nextQuad())#Molis teleiwsei H sun8hkh Ekteleitai to p2

                                    if(get_lexical[0]==upperLowerDot_token):
                                            get_lexical=lex_anal()
                                            line=get_lexical[2]
                                             
                                            if(get_lexical[0]==left_agkistro_token):
                                                    get_lexical=lex_anal()
                                                    line=get_lexical[2]
                                                    
                                                    statements()#Edw ekteleitai to S1(Statements)

                                                    genQuad("jump","_","_",Bquad)#Edw ekteleitai h 1h entolh tou P3
                                                    backPatch(cond[1],nextQuad())#Edw ektelw thn 2h entolh tou P3 an den isxuei dld h sun8hkh
                                                    
                                                    if(get_lexical[0]==right_agkistro_token):
                                                        get_lexical=lex_anal()
                                                        line=get_lexical[2]
                                                        
                                                    else:
                                                        print("ERROR:STHN whileStat LEIPEI '#}' META APO PERIEXOMENA THS WHILE. IN LINE:",line)
                                                        exit()
                                            else:
                                                
                                                statement()#S1
                                                #Edw ekteleitai to P3 sel 42
                                                genQuad("jump","_","_",Bquad)
                                                backPatch(cond[1],nextQuad())



                                    else:
                                        print("ERROR:STHN whileStat LEIPEI ':' META APO TIS SYN8HKES WHILE IN LINE:",line)
                                        exit()

                            else:
                                print("ERROR:STHN whileStat LEIPEI ')' META APO TO Condition THS WHILE IN LINE:", line)
                                exit()
                    else:
                        print("ERROR:LEIPEI '(' META APO conditions THS WHILE STHN whileStat IN LINE:", line)
                        exit()
            else:
                print("ERROR:LEIPEI H LEXH while STHN whileStat IN LINE:",line)
                exit()

        
       def expression():# Sel 14 ### Math expression
            global get_lexical
            global line
            optional_sign()
            
            T1_place=term()
            #T1,T2 einai terms
            while(get_lexical[0]==add_token or get_lexical[0]==minus_token):
                additive_op=ADD_OP()#Ennow to '+' kai to '-'
                T2_place=term()
                #EDW KALEITAI TO P1
                w=newTemp()#Nea proswrinh Metavlhth pou krataei mexri stigmhs result
                genQuad(additive_op,T1_place,T2_place,w)#Paragwgh Tetradas
                T1_place=w
            #Edw Kaleitai to P2
            E_place=T1_place
            return E_place

        
       def term():#Sel 15 ### Math Expression
            global get_lexical
            global line
                
            F1_place=factor()
            #F1,F2 einai factors
            while(get_lexical[0]==mul_token or get_lexical[0]==div_token):
                multiplicative_op=MUL_OP()#Ennow to 'x' kai to '//'
                F2_place=factor()
                #Edw kaleitai to P1(Otan exw vrei * h //)
                w=newTemp()
                genQuad(multiplicative_op,F1_place,F2_place,w)
                F1_place=w 
            #Edw kaleitai to P2
            T_place=F1_place
            return T_place


       def factor():#Sel 16 ###Math expressions
            global get_lexical
            global line

            if(get_lexical[0]==number_token):
                F_place=get_lexical[1]
                get_lexical=lex_anal()
                line=get_lexical[2]
                        
            elif(get_lexical[0]==left_parenthesi_token):
                get_lexical=lex_anal()
                line=get_lexical[2]

                #Edw kaleitai to E(expression)
                E_place=expression()
                #Edw Kaleitai to P1 Amesws Meta to expression
                F_place=E_place
                if(get_lexical[0]==right_parenthesi_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                                
                else:
                    print("ERROR:STHN factor LEIPEI ')' META APO expression. IN LINE:",line)
                    exit()
           
            elif(get_lexical[0]==id_token):
                    #Edw kaleitai to P1 Afotou dw id_token
                    F_place_temp=get_lexical[1]

                    get_lexical=lex_anal()
                    line=get_lexical[2]
                        
                    F_place=idtail(F_place_temp)
                        
            else:
                print("ERROR:STHN factor LEIPEI constant H variable H expression.IN LINE:",line)
                exit()
                
            return F_place


       def idtail(assign_v):
            global get_lexical
            global line
                
            if(get_lexical[0]==left_parenthesi_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]

                    actual_par_list()#Kaleitai h par_list
                    #Sel 35 synexeia entolwn meta thn par_list
                    w=newTemp()
                    genQuad("par",w,"RET","_")
                    genQuad("call",assign_v,"_","_")
                        
                    if(get_lexical[0]==right_parenthesi_token):
                        get_lexical=lex_anal()
                        line=get_lexical[2]
                        return w
                    else:
                        print("Error STHN id_tail Leipei ')' in Line:",line)
                        exit()
            
            return assign_v
                        

        
       def actual_par_list():
            global get_lexical
            global line 
                
            if(get_lexical[0]==number_token or get_lexical[0]==left_parenthesi_token or get_lexical[0]==id_token):
                
                anex=expression()
                #Sel 35
                genQuad("par",anex,"CV","_")#Paragetai tetrada parametrwn

                #Den evala paragwgh me genQuad REF dioti den pernaw parametrous me anafora
                while(get_lexical[0]==koma_token):#An exw polles parametrous
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    
                    anex=expression()
                    #Sel 35
                    genQuad("par",anex,"CV","_")#Paragetai tetrada parametrwn



       def optional_sign():
            global get_lexical
            global line
            if(get_lexical[0]==add_token or get_lexical[0]==minus_token):
                ADD_OP()
        

       def ADD_OP():
            global get_lexical 
            global line
            if(get_lexical[0]==add_token):
                    adder=get_lexical[1]
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    return adder#Gia na epistrepsei ton telesth '+'
                    
 

            elif(get_lexical[0]==minus_token):
                    minor=get_lexical[1]
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    return minor#Gia na epistrepsei ton telesth '-
                    
        
       def MUL_OP():
            global get_lexical 
            global line
                
            if(get_lexical[0]==mul_token):
                    multiplier=get_lexical[1]
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    return multiplier#Gia na epistrepsei ton telesth '*'
                        
            elif(get_lexical[0]==div_token):
                    divider=get_lexical[1]
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    return divider#Gia na epistrepsei ton telesth '//'
                    



       def condition():#Sel 26
            global get_lexical
            global line
            #Orizw 2 kenes Listes B_
            B_true=[]
            B_false=[]

            Boolean_T=boolterm()#Q1
            #Edw ekteleitai to p1(Metafora 4adwn stis listes)
            B_true=Boolean_T[0]
            B_false=Boolean_T[1]
                
            while(get_lexical[0]==or_token):# * sto telos
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    backPatch(B_false,nextQuad())#Edw ekteleiatai to P2(Mesa sthn while)

                    boolean_T=boolterm()#Q2

                    #Edw kai katw ekteleitai to P3
                    B_true=merge(B_true,boolean_T[0])
                    B_false=boolean_T[1]

            return B_true,B_false


  
       def boolterm():#Sel 27
            global get_lexical
            global line
            #Orizw 2 kenes listes
            Q_true=[]
            Q_false=[]
                
            Boolean_F=boolfactor()#R1(boolfactor 8a exei 2 listes)

            #Edw ekteleitai to p1 Metafora 4adwn
            Q_true=Boolean_F[0]
            Q_false=Boolean_F[1]
                
            while(get_lexical[0]==and_token):# * sto telos
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    #Edw ektlw to p2
                    backPatch(Q_true,nextQuad())

                    boolean_F=boolfactor()
                    #Edw ekteleitai to p3(1h kai 2h entolh)
                    Q_false=merge(Q_false,boolean_F[1])
                    Q_true=boolean_F[0]
            return Q_true,Q_false



       def boolfactor():
            global get_lexical
            global line

            #Orizw 2 kenes listes
            factor_True=[]
            factor_False=[]
                
            if(get_lexical[0]==not_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                        
                    if(get_lexical[0]==left_agkili_token):
                            get_lexical=lex_anal()
                            line=get_lexical[2]
                            cond=condition()#temp Metavlhth (B=condition) gia sel 31
                                
                            if(get_lexical[0]==right_agkili_token):
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]

                                    #p1 sel 31
                                    factor_True=cond[1]#R.true=B.false
                                    factor_False=cond[0]#R.false=B.true
                                        
                            else:
                                print("ERROR:STHN boolfactor LEIPEI ']' META APO Condition.  IN LINE:",line)
                                exit()
                    else:
                        print("ERROR:STHN boolfactor LEIPEI '[' META APO NOT.  IN LINE:",line)
                        exit()

            elif(get_lexical[0]==left_agkili_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                        
                    cond=condition()#Temp var (B) gia sel 29
                        
                    if(get_lexical[0]==right_agkili_token):
                            get_lexical=lex_anal()
                            line=get_lexical[2]

                            #p1 Sel 29
                            factor_True=cond[0]#R.true=B.true
                            factor_False=cond[1]#R.false=B.false

                    else:
                        print("ERROR:STHN boolfactor LEIPEI ']' META APO condition. IN LINE:",line)
                        exit()
            else:#Sel 33 apo slides
                E1_place=expression()
                relop=REL_OP()#Klhsh ths relop gia na epistrafoun telestes sugkrishs
                E2_place=expression()

                #Edw arxizei to p1 sel 33
                factor_True=makeList(nextQuad())
                genQuad(relop,E1_place,E2_place,'_')
                factor_False=makeList(nextQuad())
                genQuad("jump","_","_","_")


            return factor_True,factor_False



       def REL_OP():#Epistrefei Telestes Sugkrishs
            global get_lexical 
            global line
            #Sthn relop krataw ta token ws strings get_lexical[1](Epistrefei string onoma token)
            if(get_lexical[0]==equal_token):
                    relop=get_lexical[1]
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    return relop
                        
            elif(get_lexical[0]==smallerThan_token):
                    relop=get_lexical[1]
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    return relop
                        
            elif(get_lexical[0]==smallerORequal_token):
                    relop=get_lexical[1]
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    return relop
                        
            elif(get_lexical[0]==NOT_EQUAL_token):
                    relop=get_lexical[1]
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    return relop
                        
            elif(get_lexical[0]==largerThan_token):
                    relop=get_lexical[1]
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    return relop
            elif(get_lexical[0]==largerORequal_token):
                    relop=get_lexical[1]
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                    return relop
            else:
                print("ERROR:STHN REL_OP LEIPEI ENA APO TA: =,<,<=,!=,>,>= IN LINE:",line)
                exit()
            

       

       def call_main_part():
            global get_lexical 
            global line

            if(get_lexical[0]==if_token):
                    get_lexical=lex_anal()
                    line=get_lexical[2]
                        
                    if(get_lexical[0]==name_token):
                            get_lexical=lex_anal()
                            line=get_lexical[2]

                            if(get_lexical[0]==equal_token):
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]
                        
                                    if(get_lexical[0]==autakia_token):
                                            get_lexical = lex_anal()
                                            line = get_lexical[2]

                                            if(get_lexical[0]==main_token):
                                                get_lexical=lex_anal()
                                                line=get_lexical[2]

                                                if(get_lexical[0]==autakia_token):
                                                        get_lexical=lex_anal()
                                                        line=get_lexical[2]
                                                
                                                        if(get_lexical[0]==upperLowerDot_token):
                                                                get_lexical=lex_anal()
                                                                line=get_lexical[2]

                                                                genQuad("begin_block","main","_","_")#Ekkinhsh ths main (Edw ektelountai oi alles main)
                                                                main_function_call()
                                                                while(get_lexical[0]==id_token):
                                                                     main_function_call()
                                                                genQuad("halt","_","_","_")#Gia termatismo Programmatos
                                                                genQuad("end_block","main","_","_")#Termatismos ths main

                                                                print_array_symbol(symbol_file)
                                                                final_code(final_file)
                                                                delete_scope()

                                                                

                                                        else:
                                                            print("ERROR:STHN call_main_part LEIPEI ':' IN LINE:",line)
                                                            exit()
                                                else:
                                                    print("ERROR:STHN call_main_part LEIPOUN ''(AUTAKIA) IN LINE:",line)
                                                    exit()
                                            else:
                                                print("ERROR:STHN call_main_part LEIPEI LEXH 'MAIN' IN LINE:",line)
                                                exit()
                                    else:
                                        print("ERROR:STHN call_main_part LEIPOUN ''(AUTAKIA) IN LINE:",line)
                                        exit()
                            else:
                                print("ERROR:STHN call_main_part LEIPEI '==' IN LINE:",line)
                                exit()

                    else:
                        print("ERROR:STHN call_main_part LEIPEI H LEXH '__name__' IN LINE:",line)
                        exit()
            else:
                 print("ERROR:STHN call_main_part LEIPEI H LEXH 'IF' IN LINE:",line)
                 exit()
        
       

       def main_function_call():
            global line 
            global get_lexical
                
            if(get_lexical[0]==id_token):
                    id_main=get_lexical[1]#Kataxwrhsh onomatos synarthshs
                    get_lexical=lex_anal()
                    line=get_lexical[2]

                    if(get_lexical[0]==left_parenthesi_token):
                            get_lexical=lex_anal()
                            line=get_lexical[2]
                        
                            if(get_lexical[0]==right_parenthesi_token):
                                    get_lexical=lex_anal()
                                    line=get_lexical[2]
                                                
                                    if(get_lexical[0]==erwthmatiko_token):
                                          genQuad("call",id_main,"_","_")#Gia klhsh sunarthshs main(onoma sthn id_main)
                                          get_lexical=lex_anal()
                                          line=get_lexical[2]
                                
                                    else:
                                          print("ERROR:STHN main_function_call LEIPEI ';' IN LINE:",line)
                                          exit()
                            else:
                               print("ERROR:STHN main_function_call LEIPEI ')' IN LINE:",line)
                               exit()
                    else:
                        print("ERROR:STHN main_function_call LEIPEI '(' IN LINE:",line)
                        exit()

            else:
                print("ERROR:STHN main_function_call LEIPEI identifier IN LINE:",line)
                exit()

       startRule()#Edw ksekinoun na kalounte oi kanones-synarthseis tou suntaktikou analuth analoga to arxeio input

def get_Quads(internal_codeF):#Synarthsh pou grafei se arxeio tis 4ades endiamesou Kwdika ari8mhmenes
    for i in range(0,len(new_lst_of_quads)):
        internal_codeF.write("Quad No"+str(new_lst_of_quads[i][0])+": "+str(new_lst_of_quads[i][1])+" , "+str(new_lst_of_quads[i][2])+" , "+str(new_lst_of_quads[i][3])+" , "+str(new_lst_of_quads[i][4])+" \n")



syntax_anal()#EDW KALEITAI H SYNARTHSH SYNTAKTIKOU ANALUTH
print("SYNTAX COMPLETE")#ENDEIKTIKO MHNYMA OTI O SYNTAKTIKOS ANALUTHS DOULEUEI SWSTA EFOSON EXEI DEKTEI ARXIKO XWRIS LA8H STOUS SYNTAKTIKOUS KANONES

get_Quads(Quads_file)#Kaleitai H synarthsh tou Endiamesou Kwdika
Quads_file.close()#Kleinei to arxeio afotou prohgh8ei to grapsimo twn 4adwn se auto
print("\n")


