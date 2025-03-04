/* MSSV :2213746 */
grammar MiniGo;

@lexer::header {
from lexererr import *
}

@lexer::members {
#def __init__(self, *args, **kwargs):
#    super().__init__(*args, **kwargs)
 #   self.prev_token = None

def emit(self):
    tk = self.type

    if hasattr(self, 'prev_token'):
        #print(f"Token: {self.type}, Text: {self.text}, prev_token: {self.prev_token}")
        if tk == self.NL:
            if self.prev_token in {self.ID, self.INTLIT, self.FLOATLIT, self.STRINGLIT, self.RIGHT_BRACE, self.BOOL, self.NIL, self.RETURN, self.CONTINUE, self.BREAK}:
                self.type = self.SEMI
                self.text = ';'
            else: 
                self._input.seek(self._input.index) 
                return self.nextToken()
            
    
    if self.type == self.NL: 
        index = self._input.index
        self._input.seek(index) 
        return self.nextToken() 

    self.prev_token = tk


    if tk == self.UNCLOSE_STRING:
        result = super().emit()
        raise UncloseString(result.text)
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit()
        raise IllegalEscape(result.text)
    elif tk == self.ERROR_CHAR :
        result = super().emit()
        raise ErrorToken(result.text)
    else:
        return super().emit()
}

options {
    language=Python3;
}

program  : decl+ EOF ;

decl: vardecl | constdecl | funcdecl | typedecl;

vardecl: 'var' (ID ',')* ID ((typeID ('=' (expr ',')* expr)?) | ('=' (expr ',')* expr) 
                 | ('=' arrayVar)
                 | (ID '=' ID '{' (ID ':' expr ',')* ID ':' expr '}'))
            SEMI? ;
constdecl: 'const' ID '=' expr SEMI ;

funcdecl: 'func' ((ID '(' (param (',' param)*)? ')') | ('(' (param (',' param)*)? ')' ID '(' (param (',' param)*)? ')') )  typeID? '{' stmt* '}' SEMI? ;
param: (ID ',')* ID typeID;

typedecl: 'type' ID ('struct' '{' fielddecl* '}' | 'interface' '{' methoddecl* '}') SEMI? ;
fielddecl: ID typeID SEMI ;
methoddecl: ID '(' (param (',' param)*)? ')' typeID? SEMI ;

typeID: 'int' | 'float' | 'boolean' | 'string' | ID | arrayVar;

stmt: vardecl | assignstmt | returnstmt | ifstmt | forstmt | callstmt | breakstmt | continuestmt | funccal ;

funccal: (ID '.')? ID '(' ((expr|funccal) (',' (expr|funccal))*)? ')' SEMI? ;
assignstmt: (ID | arrayaccess | structaccess) assign_op (expr|arrayVar|funccal|arrayaccess) SEMI? ;
arrayaccess: ID '[' expr ']' ;
structaccess: ID '.' ID ;
assign_op: ':=' | '=' | '+=' | '-=' | '*=' | '/=' | '%=' ;

returnstmt: 'return' expr? SEMI ;

ifstmt: 'if' expr '{' stmt* '}' ';'? ('else' '{' stmt* '}' ';'?)? ;

forstmt: 'for' ((assignstmt SEMI expr SEMI assignstmt) 
              | (ID ',' ID ':=' 'range' ID)
              | expr) 
         '{' stmt* '}' ';'?;

callstmt: ID '(' (expr (',' expr)*)? ')' SEMI ;
breakstmt: 'break' SEMI ;
continuestmt: 'continue' SEMI ;

funcVar: ID ':' (INTLIT | FLOATLIT | STRINGLIT | BOOL | NIL | arrayVar | arrayType) ;
arrayType: '{' expr (',' expr)* '}';
arrayVar: ('[' (INTLIT|ID) ']')+ typeID? multimarray? ;
multimarray : '{' (( (multimarray ',')* multimarray) | ((expr|objectVar|funccal) (',' (expr|objectVar|funccal ))*)) '}' ;
objectVar: ID '{' (funcVar ',')* funcVar '}' ;

expr: expr ('+'|'-'|'*'|'/'|'%') expr
    | expr ('=='|'!='|'<'|'<='|'>'|'>=') expr
    | expr ('&&'|'||') expr
    | '!' expr
    | '(' expr ')'
    | ID
    | ID '.' ID ('(' (expr (',' expr)*)? ')')?
    | INTLIT
    | FLOATLIT
    | STRINGLIT
    | 'true' | 'false' | 'nil'
    | ID '{' funcVar (',' funcVar)* '}'
    | arrayVar
    | ID '[' expr ']'
    | objectVar
    | funccal
    ;

SEMI: ';' ;
COLON_ASSIGN: ':=' ;
ASSIGN: '=' ;
ADD_ASSIGN: '+=' ;
SUB_ASSIGN: '-=' ;
MUL_ASSIGN: '*=' ;
DIV_ASSIGN: '/=' ;
MOD_ASSIGN: '%=' ;

LEFT_BRACE : '{' ;
RIGHT_BRACE : '}' ;
BOOL: 'boolean' ;
BREAK: 'break' ;
CONTINUE: 'continue' ;
RETURN: 'return' ;
NIL: 'nil' ;

ID: [a-zA-Z_][a-zA-Z_0-9]* ;
INTLIT: '0' | [1-9][0-9]* | (('0b'|'0B') [01]+) | (('0o'|'0O') [0-7]+) | (('0x'|'0X') [0-9a-fA-F]+) ;
FLOATLIT: [0-9]+ '.' [0-9]* ([eE] [+-]? [0-9]+)? ;
STRINGLIT: '"' (~["\\\n] | ESCAPE_SEQUENCE)* '"' ;

fragment ESCAPE_SEQUENCE: '\\' [ntr"\\] ;

WS: [ \t\f\r]+ -> skip ;
NL: '\n' ;

COMMENT: '//' ~[\n]* -> skip ;
BLOCK_COMMENT: ('/*' .*? '*/'  | '*/'+) -> skip ;

UNCLOSE_STRING: '"' (~["\\\n] | ESCAPE_SEQUENCE)* {raise UncloseString(self.text)};
ILLEGAL_ESCAPE: '"' (~["\\] | ESCAPE_SEQUENCE)* '\\' . {raise IllegalEscape(self.text)};
ERROR_CHAR: . {raise ErrorToken(self.text)};