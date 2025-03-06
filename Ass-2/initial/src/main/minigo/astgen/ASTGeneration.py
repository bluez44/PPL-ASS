from MiniGoVisitor import MiniGoVisitor
from MiniGoParser import MiniGoParser
from functools import reduce
from AST import *

class ASTGeneration(MiniGoVisitor):
    def visitProgram(self,ctx:MiniGoParser.ProgramContext):
        return Program([self.visit(i) for i in ctx.decl()])
    
    def visitDecl(self,ctx:MiniGoParser.DeclContext):
        return self.visit(ctx.getChild(0))
    
    def visitParamlist(self, ctx: MiniGoParser.ParamlistContext):
        return reduce(lambda x, y: x + y, [self.visit(param) for param in ctx.paramdecl()])
        
    def visitParamdecl(self, ctx: MiniGoParser.ParamdeclContext):
        ids = self.visit(ctx.ids())
        datatype = self.visit(ctx.datatype())
        
        return [ParamDecl(name, datatype) for name in ids]

    def visitIds(self, ctx: MiniGoParser.IdsContext):
        return list(map(lambda id : id.getText(), ctx.ID()))

    def visitFuncdecl(self, ctx: MiniGoParser.FuncdeclContext):
        name = ctx.funcname().ID().getText()
        params = self.visit(ctx.paramlist()) if ctx.paramlist() else []
        retType = self.visit(ctx.datatype()) if ctx.datatype() else VoidType()
        body = self.visit(ctx.block()) if ctx.block() else Block([])
        
        return FuncDecl(name, params, retType, body)
    
    def visitDatatype(self, ctx: MiniGoParser.DatatypeContext):
        if ctx.intType():
            return self.visit(ctx.intType())
        elif ctx.floatType():
            return self.visit(ctx.floatType())
        elif ctx.boolType():
            return self.visit(ctx.boolType())
        elif ctx.stringType():
            return self.visit(ctx.stringType())
        elif ctx.arrayType():
            # return ArrayType(self.visit(ctx.arrayType().multidimarray()))
            return self.visit(ctx.arrayType())
        # elif ctx.ID():
        #     return StructType(ctx.ID().getText())
        else:
            return VoidType()
        
    # def visitVardecl(self,ctx:MiniGoParser.VardeclContext):
    #     return VarDecl(ctx.ID().getText(),IntType(),None)
    
    
    def visitVardecl(self, ctx: MiniGoParser.VardeclContext):
        if ctx.vardecl_nor():
            var_nor = self.visit(ctx.vardecl_nor())
            return var_nor
        elif ctx.vardecl_array():
            var_array = self.visit(ctx.vardecl_array())
            return var_array
        else:
            var_obj = self.visit(ctx.vardecl_obj())
            print('var_obj', var_obj)
        
        return VarDecl(ctx.ID().getText(),IntType(),None)
    
    def visitVardecl_nor(self, ctx: MiniGoParser.Vardecl_norContext):
        varName = ctx.ID().getText()
        varType = self.visit(ctx.datatype()) if ctx.datatype() else None
        varInit = self.visit(ctx.expr()) if ctx.expr() else None
        return VarDecl(varName, varType, varInit)
    
    def visitVardecl_array(self, ctx: MiniGoParser.Vardecl_arrayContext):
        varName = ctx.ID().getText()
        varType = self.visit(ctx.arraytype()) if ctx.arraytype() else None
        varInit = self.visit(ctx.arraylit()) if ctx.arraylit() else None
        return VarDecl(varName, varType, varInit)
    
    def visitVardecl_obj(self, ctx:MiniGoParser.Vardecl_objContext):
        varName = ctx.ID().getChild(0).getText()
        varType = Id(ctx.ID().getChild(1).getText())
        varInit = self.visit(ctx.structlit()) if ctx.structlit() else None
        
        return VarDecl(varName, varType, varInit)
    
    def visitStructType(self, ctx:MiniGoParser.StructTypeContext):
        return StructType(ctx.ID().getText(), [], [])
    
    def visitStructLiteral(self, ctx:MiniGoParser.StructLiteralContext):
        return
    
    def visitArrayType(self, ctx:MiniGoParser.ArrayTypeContext):
        eleType = self.visit(ctx.datatype())
        dimens = [self.visit(dim) for dim in ctx.dimenstype()]
        
        return ArrayType(dimens, eleType)
    
    def visitArrayLiteral(self, ctx:MiniGoParser.ArrayLiteralContext):
        eleType = self.visit(ctx.datatype()) if ctx.datatype() else None
        dimens = [self.visit(dim) for dim in ctx.dimenstype()]
        value = self.visit(ctx.multidimarray())
        # print('value', value)
        return ArrayLiteral(dimens, eleType, value)
    
    def visitDimenstype(self, ctx:MiniGoParser.DimenstypeContext):
        if ctx.INTLIT():
            return IntLiteral(int(ctx.INTLIT().getText()))
        elif ctx.ID():
            return Id(ctx.ID().getText())
        else:
            return
        
    def visitMultidimarray(self, ctx:MiniGoParser.MultidimarrayContext):
        myList = []
        if ctx.multidimarray():
            myList = [self.visit(multi) for multi in ctx.multidimarray()]
        elif ctx.expr():
            myList = [self.visit(exp) for exp in ctx.expr()]
            
        return myList
    
    def visitMethoddecl(self, ctx: MiniGoParser.MethoddeclContext):
        name = ctx.funcname().ID().getText()
        params = self.visit(ctx.paramlist()) if ctx.paramlist() else []
        retType = self.visit(ctx.datatype()) if ctx.datatype() else VoidType()
        body = Block([self.visit(stmt).getText() for stmt in ctx.block().stmt()])
        func = FuncDecl(name, params, retType, body)
        receiver = ctx.reciver().getChild(0).getText()
        recType = ctx.reciver().getChild(1).getText()
        
        return MethodDecl(receiver, recType, func)
    
    def visitExpr(self, ctx: MiniGoParser.ExprContext):
        if ctx.term():
            return self.visit(ctx.term())
        elif ctx.ADD_OP():
            return BinaryOp(ctx.ADD_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.SUB_OP():
            return BinaryOp(ctx.SUB_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.MUL_OP():
            return BinaryOp(ctx.MUL_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.DIV_OP():
            return BinaryOp(ctx.DIV_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1))) 
        elif ctx.MOD_OP():
            return BinaryOp(ctx.MOD_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.EQ_OP():
            return BinaryOp(ctx.EQ_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.NEQ_OP():
            return BinaryOp(ctx.NEQ_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.LT_OP():
            return BinaryOp(ctx.LT_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.LTEQ_OP():
            return BinaryOp(ctx.LTEQ_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.GT_OP():
            return BinaryOp(ctx.GT_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.GTEQ_OP():
            return BinaryOp(ctx.GTEQ_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.AND_OP():
            return BinaryOp(ctx.AND_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.OR_OP():
            return BinaryOp(ctx.OR_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
        elif ctx.NOT_OP():
            return UnaryOp(ctx.NOT_OP().getText(), self.visit(ctx.expr()))
        elif ctx.arrayLiteral():
            # print(ctx.arraylit().getText())
            return self.visit(ctx.arrayLiteral())
        return None
    
    def visitTerm(self, ctx: MiniGoParser.TermContext):
        if ctx.INTLIT():
            return UnaryOp(ctx.SUB_OP().getText(), IntLiteral(int(ctx.INTLIT().getText()))) if ctx.SUB_OP() else IntLiteral(int(ctx.INTLIT().getText()))
        elif ctx.FLOATLIT():
            return UnaryOp(ctx.SUB_OP().getText(), FloatLiteral(float(ctx.FLOATLIT().getText()))) if ctx.SUB_OP() else  FloatLiteral(float(ctx.FLOATLIT().getText()))
        elif ctx.BOOLLIT():
            return BooleanLiteral(bool(ctx.BOOLLIT().getText()))
        elif ctx.STRINGLIT():
            return StringLiteral(ctx.STRINGLIT().getText())
        elif ctx.NIL():
            return NilLiteral()
        else:
            return
    
    def visitConstdecl(self, ctx: MiniGoParser.ConstdeclContext):
        conName = ctx.ID().getText()
        conType = self.visit(ctx.datatype()) if ctx.datatype() else None
        iniExpr = self.visit(ctx.expr())
        
        return ConstDecl(conName,conType,iniExpr)

    def visitIntType(self, ctx:MiniGoParser.DatatypeContext):
        return IntType()

    def visitFloatType(self, ctx:MiniGoParser.DatatypeContext):
        return FloatType()

    def visitBoolType(self, ctx:MiniGoParser.DatatypeContext):
        return BoolType()

    def visitStringType(self, ctx:MiniGoParser.DatatypeContext):
        return StringType()

    def visitVoidType(self, ctx:MiniGoParser.DatatypeContext):
        return VoidType()

    def visitStructType(self, ctx:MiniGoParser.DatatypeContext):
        return

    def visitInterfaceType(self, ctx:MiniGoParser.InterfaceTypeContext):
        name = ctx.ID().getText()
        methods = [self.visit(prototype) for prototype in ctx.prototype()]
        # print('-------------------------------------------------------------')
        # print(name,methods)
        # print('-------------------------------------------------------------')
        return InterfaceType(name,methods)

    def visitPrototype(self, ctx:MiniGoParser.PrototypeContext):
        name = ctx.ID().getText()
        params = self.visit(ctx.paramlist()) if ctx.paramlist() else []
        
        if params:
            params = [param.parType for param in params]
        
        retType = self.visit(ctx.datatype()) if ctx.datatype() else VoidType()
        # print(name,retType,params)
        
        return Prototype(name,params,retType)

    def visitBlock(self, ctx:MiniGoParser.BlockContext):
        stmtList = [self.visit(stmt) for stmt in ctx.stmt()] if ctx.stmt() else []
        return Block(stmtList)
    
    def visitStmt(self, ctx:MiniGoParser.StmtContext):
        if ctx.assignstmt():
            return self.visit(ctx.assignstmt())
        elif ctx.ifstmt():
            return self.visit(ctx.ifstmt())
        elif ctx.forstmt():
            return self.visit(ctx.forstmt())
        elif ctx.continueStmt():
            return self.visit(ctx.continueStmt())
        elif ctx.breakStmt():
            return self.visit(ctx.breakStmt())
        elif ctx.returnStmt():
            return self.visit(ctx.returnStmt())
        elif ctx.expr():
            return self.visit(ctx.expr())
        
        return

    def visitAssignstmt(self, ctx:MiniGoParser.AssignstmtContext):
        lval = self.visit(ctx.lval())
        
        if ctx.ADD_ASS_OP():
            rExpr = BinaryOp(ctx.ADD_ASS_OP().getText(),self.visit(ctx.lval()),self.visit(ctx.expr()))
        elif ctx.SUB_ASS_OP():
            rExpr = BinaryOp(ctx.SUB_ASS_OP().getText(),self.visit(ctx.lval()),self.visit(ctx.expr()))
        elif ctx.MUL_ASS_OP():
            rExpr = BinaryOp(ctx.MUL_ASS_OP().getText(),self.visit(ctx.lval()),self.visit(ctx.expr()))
        elif ctx.DIV_ASS_OP():
            rExpr = BinaryOp(ctx.DIV_ASS_OP().getText(),self.visit(ctx.lval()),self.visit(ctx.expr()))
        elif ctx.MOD_ASS_OP():
            rExpr = BinaryOp(ctx.MOD_ASS_OP().getText(),self.visit(ctx.lval()),self.visit(ctx.expr()))
        elif ctx.ASS_OP():
            rExpr = self.visit(ctx.expr())
        print('lval',lval)
        print('rExpr',rExpr)
        return
    
    def visitLval(self, ctx:MiniGoParser.LvalContext):
        if ctx.ID():
            return Id(ctx.ID().getText())
        elif ctx.fieldAccess():
            return self.visit(ctx.fieldAccess())
        elif ctx.arrayCell():
            return self.visit(ctx.arrayCell())
        return

    def visitArrayCell(self, ctx:MiniGoParser.ArrayCellContext):
        arr = ctx.ID().getText()
        idx = self.visit(ctx.arrayAccess())
        return ArrayCell(arr,idx)
    
    def visitArrayAccess(self, ctx:MiniGoParser.ArrayAccessContext):
        # print('ctx.INTLIT()',ctx.INTLIT()[0])
        return [IntLiteral(idx) for idx in ctx.INTLIT()]
    
    def visitFieldAccess(self, ctx:MiniGoParser.FieldAccessContext):
        receiver = ArrayCell(ctx.ID()[0].getText(),self.visit(ctx.arrayAccess())) if ctx.arrayAccess() else ctx.ID()[0].getText()
        field = ctx.ID()[1].getText()
        return FieldAccess(receiver,field)

    def visitIf(self, ctx:MiniGoParser.StmtContext):
        return

    def visitForBasic(self, ctx:MiniGoParser.StmtContext):
        return

    def visitForStep(self, ctx:MiniGoParser.StmtContext):
        return

    def visitForEach(self, ctx:MiniGoParser.StmtContext):
        return

    def visitContinue(self, ctx:MiniGoParser.StmtContext):
        return

    def visitBreak(self, ctx:MiniGoParser.StmtContext):
        return

    def visitReturn(self, ctx:MiniGoParser.StmtContext):
        return

    def visitId(self, ctx:MiniGoParser.DimenstypeContext):
        return ID(ctx.ID().getText())

    # def visitArrayCell(self, ctx:MiniGoParser.)

    # def visitFieldAccess(self, ctx:MiniGoParser.)

    # def visitBinaryOp(self, ctx:MiniGoParser.)

    # def visitUnaryOp(self, ctx:MiniGoParser.)

    # def visitFuncCall(self, ctx:MiniGoParser.)

    # def visitMethCall(self, ctx:MiniGoParser.)

    def visitIntLiteral(self, ctx:MiniGoParser.DimenstypeContext):
        print('Vist IntLiteral')
        return IntLiteral(ctx.INTLIT().getText())

    # def visitFloatLiteral(self, ctx:MiniGoParser.)

    # def visitBooleanLiteral(self, ctx:MiniGoParser.)

    # def visitStringLiteral(self, ctx:MiniGoParser.)

    # def visitArrayLiteral(self, ctx:MiniGoParser.)

    # def visitStructLiteral(self, ctx:MiniGoParser.)

    # def visitNilLiteral(self, ctx:MiniGoParser.)

