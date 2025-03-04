# Generated from d:/QuangVinh/HCMUT/THIRD-YEAR/PPL/ASS/Ass-1-TrongTruong/initial/initial/src/main/minigo/parser/MiniGo.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .MiniGoParser import MiniGoParser
else:
    from MiniGoParser import MiniGoParser

# This class defines a complete listener for a parse tree produced by MiniGoParser.
class MiniGoListener(ParseTreeListener):

    # Enter a parse tree produced by MiniGoParser#program.
    def enterProgram(self, ctx:MiniGoParser.ProgramContext):
        pass

    # Exit a parse tree produced by MiniGoParser#program.
    def exitProgram(self, ctx:MiniGoParser.ProgramContext):
        pass


    # Enter a parse tree produced by MiniGoParser#decl.
    def enterDecl(self, ctx:MiniGoParser.DeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#decl.
    def exitDecl(self, ctx:MiniGoParser.DeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#vardecl.
    def enterVardecl(self, ctx:MiniGoParser.VardeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#vardecl.
    def exitVardecl(self, ctx:MiniGoParser.VardeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#constdecl.
    def enterConstdecl(self, ctx:MiniGoParser.ConstdeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#constdecl.
    def exitConstdecl(self, ctx:MiniGoParser.ConstdeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#funcdecl.
    def enterFuncdecl(self, ctx:MiniGoParser.FuncdeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#funcdecl.
    def exitFuncdecl(self, ctx:MiniGoParser.FuncdeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#param.
    def enterParam(self, ctx:MiniGoParser.ParamContext):
        pass

    # Exit a parse tree produced by MiniGoParser#param.
    def exitParam(self, ctx:MiniGoParser.ParamContext):
        pass


    # Enter a parse tree produced by MiniGoParser#typedecl.
    def enterTypedecl(self, ctx:MiniGoParser.TypedeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#typedecl.
    def exitTypedecl(self, ctx:MiniGoParser.TypedeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#fielddecl.
    def enterFielddecl(self, ctx:MiniGoParser.FielddeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#fielddecl.
    def exitFielddecl(self, ctx:MiniGoParser.FielddeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#methoddecl.
    def enterMethoddecl(self, ctx:MiniGoParser.MethoddeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#methoddecl.
    def exitMethoddecl(self, ctx:MiniGoParser.MethoddeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#typeID.
    def enterTypeID(self, ctx:MiniGoParser.TypeIDContext):
        pass

    # Exit a parse tree produced by MiniGoParser#typeID.
    def exitTypeID(self, ctx:MiniGoParser.TypeIDContext):
        pass


    # Enter a parse tree produced by MiniGoParser#stmt.
    def enterStmt(self, ctx:MiniGoParser.StmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#stmt.
    def exitStmt(self, ctx:MiniGoParser.StmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#funccal.
    def enterFunccal(self, ctx:MiniGoParser.FunccalContext):
        pass

    # Exit a parse tree produced by MiniGoParser#funccal.
    def exitFunccal(self, ctx:MiniGoParser.FunccalContext):
        pass


    # Enter a parse tree produced by MiniGoParser#assignstmt.
    def enterAssignstmt(self, ctx:MiniGoParser.AssignstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#assignstmt.
    def exitAssignstmt(self, ctx:MiniGoParser.AssignstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#arrayaccess.
    def enterArrayaccess(self, ctx:MiniGoParser.ArrayaccessContext):
        pass

    # Exit a parse tree produced by MiniGoParser#arrayaccess.
    def exitArrayaccess(self, ctx:MiniGoParser.ArrayaccessContext):
        pass


    # Enter a parse tree produced by MiniGoParser#structaccess.
    def enterStructaccess(self, ctx:MiniGoParser.StructaccessContext):
        pass

    # Exit a parse tree produced by MiniGoParser#structaccess.
    def exitStructaccess(self, ctx:MiniGoParser.StructaccessContext):
        pass


    # Enter a parse tree produced by MiniGoParser#assign_op.
    def enterAssign_op(self, ctx:MiniGoParser.Assign_opContext):
        pass

    # Exit a parse tree produced by MiniGoParser#assign_op.
    def exitAssign_op(self, ctx:MiniGoParser.Assign_opContext):
        pass


    # Enter a parse tree produced by MiniGoParser#returnstmt.
    def enterReturnstmt(self, ctx:MiniGoParser.ReturnstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#returnstmt.
    def exitReturnstmt(self, ctx:MiniGoParser.ReturnstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#ifstmt.
    def enterIfstmt(self, ctx:MiniGoParser.IfstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#ifstmt.
    def exitIfstmt(self, ctx:MiniGoParser.IfstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#forstmt.
    def enterForstmt(self, ctx:MiniGoParser.ForstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#forstmt.
    def exitForstmt(self, ctx:MiniGoParser.ForstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#callstmt.
    def enterCallstmt(self, ctx:MiniGoParser.CallstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#callstmt.
    def exitCallstmt(self, ctx:MiniGoParser.CallstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#breakstmt.
    def enterBreakstmt(self, ctx:MiniGoParser.BreakstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#breakstmt.
    def exitBreakstmt(self, ctx:MiniGoParser.BreakstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#continuestmt.
    def enterContinuestmt(self, ctx:MiniGoParser.ContinuestmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#continuestmt.
    def exitContinuestmt(self, ctx:MiniGoParser.ContinuestmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#funcVar.
    def enterFuncVar(self, ctx:MiniGoParser.FuncVarContext):
        pass

    # Exit a parse tree produced by MiniGoParser#funcVar.
    def exitFuncVar(self, ctx:MiniGoParser.FuncVarContext):
        pass


    # Enter a parse tree produced by MiniGoParser#arrayType.
    def enterArrayType(self, ctx:MiniGoParser.ArrayTypeContext):
        pass

    # Exit a parse tree produced by MiniGoParser#arrayType.
    def exitArrayType(self, ctx:MiniGoParser.ArrayTypeContext):
        pass


    # Enter a parse tree produced by MiniGoParser#arrayVar.
    def enterArrayVar(self, ctx:MiniGoParser.ArrayVarContext):
        pass

    # Exit a parse tree produced by MiniGoParser#arrayVar.
    def exitArrayVar(self, ctx:MiniGoParser.ArrayVarContext):
        pass


    # Enter a parse tree produced by MiniGoParser#multimarray.
    def enterMultimarray(self, ctx:MiniGoParser.MultimarrayContext):
        pass

    # Exit a parse tree produced by MiniGoParser#multimarray.
    def exitMultimarray(self, ctx:MiniGoParser.MultimarrayContext):
        pass


    # Enter a parse tree produced by MiniGoParser#objectVar.
    def enterObjectVar(self, ctx:MiniGoParser.ObjectVarContext):
        pass

    # Exit a parse tree produced by MiniGoParser#objectVar.
    def exitObjectVar(self, ctx:MiniGoParser.ObjectVarContext):
        pass


    # Enter a parse tree produced by MiniGoParser#expr.
    def enterExpr(self, ctx:MiniGoParser.ExprContext):
        pass

    # Exit a parse tree produced by MiniGoParser#expr.
    def exitExpr(self, ctx:MiniGoParser.ExprContext):
        pass



del MiniGoParser