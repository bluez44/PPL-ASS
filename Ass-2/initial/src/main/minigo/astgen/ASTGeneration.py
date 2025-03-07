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
    
    def visitMethoddecl(self, ctx: MiniGoParser.MethoddeclContext):
        name = ctx.funcname().ID().getText()
        params = self.visit(ctx.paramlist()) if ctx.paramlist() else []
        retType = self.visit(ctx.datatype()) if ctx.datatype() else VoidType()
        body = self.visit(ctx.block()) if ctx.block() else Block([])
        func = FuncDecl(name, params, retType, body)
        receiver = ctx.reciver().getText()
        recType = self.visit(ctx.recType())
        
        return MethodDecl(receiver, recType, func)
    
    def visitRecType(self, ctx:MiniGoParser.RecTypeContext):
        return Id(ctx.ID().getText())
    
    # def visitFuncname(self, ctx: MiniGoParser.FuncnameContext):
    #     return Id(ctx.ID().getText())
    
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
            return self.visit(ctx.arrayType())
        elif ctx.ID():
            return Id(ctx.ID().getText())
        else:
            return VoidType()
    
    def visitVardecl(self, ctx: MiniGoParser.VardeclContext):
        # print('vardecl test -----------------------------------------')
        if ctx.vardecl_nor():
            return self.visit(ctx.vardecl_nor())
        elif ctx.vardecl_init():
            return self.visit(ctx.vardecl_init())
    
    def visitVardecl_nor(self, ctx: MiniGoParser.Vardecl_norContext):
        varName = ctx.ID().getText()
        varType = self.visit(ctx.datatype())
        varInit = self.visit(ctx.expr()) if ctx.expr() else None
        return VarDecl(varName, varType, varInit)
    
    def visitVardecl_init(self, ctx:MiniGoParser.Vardecl_initContext):
        varName = ctx.ID().getText()
        varInit = self.visit(ctx.expr())
        
        # print('varInit', varInit)
        
        return VarDecl(varName, None, varInit)
    
    # def visitVardecl_array(self, ctx: MiniGoParser.Vardecl_arrayContext):
    #     varName = ctx.ID().getText()
    #     varType = self.visit(ctx.arraytype()) if ctx.arraytype() else None
    #     varInit = self.visit(ctx.arraylit()) if ctx.arraylit() else None
    #     return VarDecl(varName, varType, varInit)
    
    # def visitVardecl_obj(self, ctx:MiniGoParser.Vardecl_objContext):
    #     varName = ctx.ID().getChild(0).getText()
    #     varType = Id(ctx.ID().getChild(1).getText()) if ctx.ID().getChild(1) else None
    #     varInit = self.visit(ctx.structlit()) if ctx.structlit() else None
        
    #     return VarDecl(varName, varType, varInit)
    
    def visitStructLiteral(self, ctx:MiniGoParser.StructLiteralContext):
        name = ctx.ID().getText()
        elements = [self.visit(param) for param in ctx.funcVar()]
        # print('elements',elements)
        return StructLiteral(name, elements)
    
    def visitFuncVar(self, ctx:MiniGoParser.FuncVarContext):
        name = ctx.ID().getText()
        value = self.visit(ctx.expr()) if ctx.expr() else self.visit(ctx.arrayVar())
        return (name, value)
    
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
        if ctx.multidimarray():
            myList = [self.visit(multi) for multi in ctx.multidimarray()]
        elif ctx.expr():
            myList = [self.visit(exp) for exp in ctx.expr()]
            
        return myList
    
    def visitCompare_op(self, ctx:MiniGoParser.Compare_opContext):
        if ctx.EQ_OP():
            return ctx.EQ_OP().getText()
        elif ctx.NEQ_OP():
            return ctx.NEQ_OP().getText()
        elif ctx.LT_OP():
            return ctx.LT_OP().getText()
        elif ctx.LTEQ_OP():
            return ctx.LTEQ_OP().getText()
        elif ctx.GT_OP():
            return ctx.GT_OP().getText()
        elif ctx.GTEQ_OP():
            return ctx.GTEQ_OP().getText()

    
    def visitExpr(self, ctx:MiniGoParser.ExprContext):
        return self.visit(ctx.exprOr())
    
    def visitExprOr(self, ctx:MiniGoParser.ExprOrContext):
        if ctx.OR_OP():
            return BinaryOp(ctx.OR_OP().getText(), self.visit(ctx.exprOr()), self.visit(ctx.exprAnd()))
        else:
            return self.visit(ctx.exprAnd())
        
    def visitExprAnd(self, ctx:MiniGoParser.ExprAndContext):
        if ctx.AND_OP():
            return BinaryOp(ctx.AND_OP().getText(), self.visit(ctx.exprAnd()), self.visit(ctx.exprCmp()))
        else:
            return self.visit(ctx.exprCmp())
        
    def visitExprCmp(self, ctx:MiniGoParser.ExprCmpContext):
        if ctx.compare_op():
            return BinaryOp(self.visit(ctx.compare_op()), self.visit(ctx.exprCmp()), self.visit(ctx.exprAdd()))
        else:
            return self.visit(ctx.exprAdd())
    
    def visitExprAdd(self, ctx:MiniGoParser.ExprAddContext):
        if ctx.ADD_OP():
            return BinaryOp(ctx.ADD_OP().getText(), self.visit(ctx.exprAdd()), self.visit(ctx.exprMul()))
        elif ctx.SUB_OP():
            return BinaryOp(ctx.SUB_OP().getText(), self.visit(ctx.exprAdd()), self.visit(ctx.exprMul()))
        else:
            return self.visit(ctx.exprMul())
        
    def visitExprMul(self, ctx:MiniGoParser.ExprMulContext):
        if ctx.MUL_OP():
            return BinaryOp(ctx.MUL_OP().getText(), self.visit(ctx.exprMul()), self.visit(ctx.exprUnary()))
        elif ctx.DIV_OP():
            return BinaryOp(ctx.DIV_OP().getText(), self.visit(ctx.exprMul()), self.visit(ctx.exprUnary()))
        elif ctx.MOD_OP():
            return BinaryOp(ctx.MOD_OP().getText(), self.visit(ctx.exprMul()), self.visit(ctx.exprUnary()))
        else:
            return self.visit(ctx.exprUnary())
        
    def visitExprUnary(self, ctx:MiniGoParser.ExprUnaryContext):
        if ctx.SUB_OP():
            return UnaryOp(ctx.SUB_OP().getText(), self.visit(ctx.exprUnary()))
        elif ctx.NOT_OP():
            return UnaryOp(ctx.NOT_OP().getText(), self.visit(ctx.exprUnary()))
        else:
            return self.visit(ctx.exprPostfix())
        
    def visitExprPostfix(self, ctx:MiniGoParser.ExprPostfixContext):
        if ctx.exprPostfix() and ctx.expr():
            arr = self.visit(ctx.exprPostfix())
            idx = [self.visit(ctx.expr())]
            return ArrayCell(arr, idx)
        elif ctx.left_paren() and ctx.right_paren():
            receiver = self.visit(ctx.exprPostfix())
            metName = ctx.ID().getText()
            args = self.visit(ctx.arglist()) if ctx.arglist() else []
            return MethCall(receiver, metName, args)
        elif ctx.exprPostfix() and ctx.ID():
            receiver = self.visit(ctx.exprPostfix())
            field = ctx.ID().getText()
            return FieldAccess(receiver, field)
        else:
            return self.visit(ctx.exprPostfixTail())
        
    def visitExprPostfixTail(self, ctx:MiniGoParser.ExprPostfixTailContext):
        if ctx.literal():
            return self.visit(ctx.literal())
        elif ctx.structLiteral():
            return self.visit(ctx.structLiteral())
        elif ctx.arrayLiteral():
            return self.visit(ctx.arrayLiteral())
        elif ctx.right_paren() and ctx.left_paren():
            if ctx.expr():
                return self.visit(ctx.expr())
            else:
                funName = ctx.ID().getText()
                args = self.visit(ctx.arglist()) if ctx.arglist() else []
                return FuncCall(funName, args)
        elif ctx.ID():
            return Id(ctx.ID().getText())
    
    # def visitParenthesesExpr(self, ctx:MiniGoParser.ParenthesesExprContext):
    #     return self.visit(ctx.expr())
    # def visitNExpr(self, ctx:MiniGoParser.NExprContext):
    #     return UnaryOp(ctx.NOT_OP().getText(), self.visit(ctx.expr()))
    
    # def visitSubIntLit(self, ctx:MiniGoParser.SubIntLitContext):
    #     return UnaryOp(ctx.SUB_OP().getText(), IntLiteral(ctx.INTLIT().getText()))
    
    # def visitSubFloatLit(self, ctx:MiniGoParser.SubFloatLitContext):
    #     return UnaryOp(ctx.SUB_OP().getText(), FloatLiteral(ctx.FLOATLIT().getText()))
    
    # def visitExpr(self, ctx: MiniGoParser.ExprContext):
    #     if ctx.parenthesesExpr():
    #         return self.visit(ctx.parenthesesExpr())
    #     elif ctx.fieldAccess():
    #         return self.visit(ctx.fieldAccess())
    #     elif ctx.arrayCell():
    #         return self.visit(ctx.arrayCell())
    #     elif ctx.nExpr():
    #         return self.visit(ctx.nExpr())
    #     elif ctx.subIntLit():
    #         return self.visit(ctx.subIntLit())
    #     elif ctx.subFloatLit():
    #         return self.visit(ctx.subFloatLit())
    #     elif ctx.term():
    #         return self.visit(ctx.term())
    #     elif ctx.MUL_OP():
    #         return BinaryOp(ctx.MUL_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.DIV_OP():
    #         return BinaryOp(ctx.DIV_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1))) 
    #     elif ctx.MOD_OP():
    #         return BinaryOp(ctx.MOD_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.ADD_OP():
    #         return BinaryOp(ctx.ADD_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.SUB_OP():
    #         return BinaryOp(ctx.SUB_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.EQ_OP():
    #         return BinaryOp(ctx.EQ_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.NEQ_OP():
    #         return BinaryOp(ctx.NEQ_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.LT_OP():
    #         return BinaryOp(ctx.LT_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.LTEQ_OP():
    #         return BinaryOp(ctx.LTEQ_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.GT_OP():
    #         return BinaryOp(ctx.GT_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.GTEQ_OP():
    #         return BinaryOp(ctx.GTEQ_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.AND_OP():
    #         return BinaryOp(ctx.AND_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.OR_OP():
    #         return BinaryOp(ctx.OR_OP().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))
    #     elif ctx.arrayLiteral():
    #         return self.visit(ctx.arrayLiteral())
    #     elif ctx.structLiteral():
    #         return self.visit(ctx.structLiteral())
    #     # elif ctx.expr():
    #     #     return self.visit(ctx.expr())
    #     elif ctx.methCall():
    #         return self.visit(ctx.methCall())
    #     elif ctx.funcCall():
    #         return self.visit(ctx.funcCall())
    #     # elif ctx.methCallRecv():
    #     #     return self.visit(ctx.methCallRecv())
    #     # elif ctx.fieldAccessRecv():
    #     #     return self.visit(ctx.fieldAccessRecv())
    #     elif ctx.arrayCellArr():
    #         return self.visit(ctx.arrayCellArr())
    #     return None
    
    def visitLiteral(self, ctx: MiniGoParser.LiteralContext):
        if ctx.INTLIT():
            return UnaryOp(ctx.SUB_OP().getText(), IntLiteral(ctx.INTLIT().getText())) if ctx.SUB_OP() else IntLiteral(ctx.INTLIT().getText())
        elif ctx.FLOATLIT():
            return UnaryOp(ctx.SUB_OP().getText(), FloatLiteral(ctx.FLOATLIT().getText())) if ctx.SUB_OP() else  FloatLiteral(ctx.FLOATLIT().getText())
        elif ctx.BOOLLIT():
            return BooleanLiteral(ctx.BOOLLIT().getText())
        elif ctx.STRINGLIT():
            # print('strlit', ctx.STRINGLIT().getText())
            return StringLiteral(ctx.STRINGLIT().getText())
        elif ctx.NILIT():
            return NilLiteral()
        elif ctx.ID():
            return Id(ctx.ID().getText())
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

    def visitStructType(self, ctx:MiniGoParser.StructTypeContext):
        name = ctx.ID().getText()
        elements = [self.visit(e) for e in ctx.element()] if ctx.element() else []
        methods = [self.visit(m) for m in ctx.method()] if ctx.method() else []
        # print(name,elements,methods)
        return StructType(name,elements,methods)
    
    def visitElement(self, ctx:MiniGoParser.ElementContext):
        return (ctx.ID().getText(),self.visit(ctx.datatype()))
    
    def visitMethod(self, ctx:MiniGoParser.MethodContext):
        return self.visit(ctx.methoddecl())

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
        # print('visit stmt-----------------------------------')
        if ctx.block():
            return self.visit(ctx.block())
        elif ctx.decl():
            return self.visit(ctx.decl())
        elif ctx.assignStmt():
            return self.visit(ctx.assignStmt())
        elif ctx.ifStmt():
            return self.visit(ctx.ifStmt())
        elif ctx.forStmt():
            return self.visit(ctx.forStmt())
        elif ctx.continueStmt():
            return self.visit(ctx.continueStmt())
        elif ctx.breakStmt():
            return self.visit(ctx.breakStmt())
        elif ctx.returnStmt():
            return self.visit(ctx.returnStmt())
        elif ctx.funcCall():
            return self.visit(ctx.funcCall())
        elif ctx.methCall():
            return self.visit(ctx.methCall())
        return

    def visitAssignStmt(self, ctx:MiniGoParser.AssignStmtContext):
        lval = self.visit(ctx.lval())
        
        if ctx.ADD_ASS_OP():
            rExpr = BinaryOp(ctx.ADD_ASS_OP().getText()[:-1],self.visit(ctx.lval()),self.visit(ctx.expr()))
        elif ctx.SUB_ASS_OP():
            rExpr = BinaryOp(ctx.SUB_ASS_OP().getText()[:-1],self.visit(ctx.lval()),self.visit(ctx.expr()))
        elif ctx.MUL_ASS_OP():
            rExpr = BinaryOp(ctx.MUL_ASS_OP().getText()[:-1],self.visit(ctx.lval()),self.visit(ctx.expr()))
        elif ctx.DIV_ASS_OP():
            rExpr = BinaryOp(ctx.DIV_ASS_OP().getText()[:-1],self.visit(ctx.lval()),self.visit(ctx.expr()))
        elif ctx.MOD_ASS_OP():
            rExpr = BinaryOp(ctx.MOD_ASS_OP().getText()[:-1],self.visit(ctx.lval()),self.visit(ctx.expr()))
        elif ctx.ASS_OP():
            rExpr = self.visit(ctx.expr())
        # print('lval',lval)
        # print('rExpr',rExpr)
        return Assign(lval,rExpr)
    
    def visitLval(self, ctx:MiniGoParser.LvalContext):
        if ctx.ID():
            return Id(ctx.ID().getText())
        elif ctx.fieldAccess():
            return self.visit(ctx.fieldAccess())
        elif ctx.arrayCell():
            return self.visit(ctx.arrayCell())
        return

    def visitArrayCell(self, ctx:MiniGoParser.ArrayCellContext):
        arr = self.visit(ctx.arrayCellArr())
        idx = self.visit(ctx.arrayAccess())
        return ArrayCell(arr,idx)
    
    def visitArrayCellArr(self, ctx:MiniGoParser.ArrayCellArrContext):
        if ctx.expr():
            return self.visit(ctx.expr())
        elif ctx.ID():
            return Id(ctx.ID().getText())
        elif ctx.funcCall():
            return self.visit(ctx.funcCall())
        elif ctx.fieldAccess():
            return self.visit(ctx.fieldAcess())
        return 
    
    def visitArrayAccess(self, ctx:MiniGoParser.ArrayAccessContext):
        # print('ctx.INTLIT()',ctx.INTLIT()[0])
        idx = [IntLiteral(idx) for idx in ctx.INTLIT()] if ctx.INTLIT() else [self.visit(exp) for exp in ctx.expr()]
        # print('idx',idx)
        return idx
    
    def visitFieldAccess(self, ctx:MiniGoParser.FieldAccessContext):
        receiver = self.visit(ctx.fieldAccessRecv())
        field = ctx.ID().getText() if ctx.ID() else str(self.visit(ctx.arrayCell()))
        
        return FieldAccess(receiver,field)
    
    def visitFieldAccessRecv(self, ctx:MiniGoParser.FieldAccessRecvContext):
        if ctx.expr():
            return self.visit(ctx.expr())
        elif ctx.ID():
            return Id(ctx.ID().getText())
        elif ctx.funcCall():
            return self.visit(ctx.funcCall())
        elif ctx.arrayCell():
            return self.visit(ctx.arrayCell())
        elif ctx.methCall():
            return self.visit(ctx.methCall())
        return

    def visitIfStmt(self, ctx:MiniGoParser.IfStmtContext):
        expr = self.visit(ctx.expr())
        then = self.visit(ctx.then())
        stmt = self.visit(ctx.stmt()) if ctx.stmt() else None
        
        # print('expr',expr)
        # print('------------------------------------------')
        # print('then',then)
        # print('------------------------------------------')
        # print('stmt',stmt)
        # print('------------------------------------------')
        
        return If(expr,then,stmt)
    
    def visitThen(self, ctx:MiniGoParser.ThenContext):
        return self.visit(ctx.stmt())

    def visitForStmt(self, ctx:MiniGoParser.ForStmtContext):
        if ctx.forBasic():
            return self.visit(ctx.forBasic())
        elif ctx.forStep():
            return self.visit(ctx.forStep())
        elif ctx.forEach():
            return self.visit(ctx.forEach())
        return

    def visitForBasic(self, ctx:MiniGoParser.ForBasicContext):
        cond = self.visit(ctx.expr())
        loop = self.visit(ctx.block())
        # print('cond',cond)
        # print('loop',loop)
        return ForBasic(cond,loop)

    def visitForStep(self, ctx:MiniGoParser.ForStepContext):
        init = self.visit(ctx.forStepInitialization())
        cond = self.visit(ctx.expr())
        upda = self.visit(ctx.assignStmt())
        loop = self.visit(ctx.block())
        # print('init',init)
        # print('cond',cond)
        # print('upda',upda)
        # print('loop',loop)
        return ForStep(init,cond,upda,loop)

    def visitForStepInitialization(self, ctx:MiniGoParser.ForStepInitializationContext):
        return self.visit(ctx.assignStmt()) if ctx.assignStmt() else self.visit(ctx.vardecl())

    def visitForEach(self, ctx:MiniGoParser.ForEachContext):
        idx = Id(ctx.ID()[0].getText())
        value = Id(ctx.ID()[1].getText())
        arr = self.visit(ctx.expr())
        loop = self.visit(ctx.block())
        
        # print('idx', idx)
        # print('value', value)
        # print('arr', arr)
        # print('loop', loop)
        
        return ForEach(idx,value,arr,loop)

    def visitContinueStmt(self, ctx:MiniGoParser.ContinueStmtContext):
        return Continue()

    def visitBreakStmt(self, ctx:MiniGoParser.BreakStmtContext):
        return Break()

    def visitReturnStmt(self, ctx:MiniGoParser.ReturnStmtContext):
        expr = self.visit(ctx.expr()) if ctx.expr() else None
        return Return(expr)

    def visitFuncCall(self, ctx:MiniGoParser.FuncCallContext):
        # funName = ctx.ID().getText()
        # args = self.visit(ctx.arglist()) if ctx.arglist() else []
        # # print('funName',funName)
        # # print('args',args)
        # return FuncCall(funName,args)
        funName = ctx.ID().getText()
        args = self.visit(ctx.arglist()) if ctx.arglist() else []
        return FuncCall(funName, args)
    
    def visitMethCall(self, ctx:MiniGoParser.MethCallContext):
        # receiver = self.visit(ctx.methCallRecv())
        # metName = ctx.ID().getText()
        # args = self.visit(ctx.arglist()) if ctx.arglist() else []
        # # print('receiver',receiver)
        # # print('metName',metName)
        # # print('args',args)
        # return MethCall(receiver, metName, args)
        receiver = self.visit(ctx.exprPostfix())
        metName = ctx.ID().getText()
        args = self.visit(ctx.arglist()) if ctx.arglist() else []
        return MethCall(receiver, metName, args)
    
    def visitMethCallRecv(self, ctx:MiniGoParser.MethCallRecvContext):
        if ctx.expr():
            return self.visit(ctx.expr());
        elif ctx.funcCall():
            return self.visit(ctx.funcCall())
        elif ctx.arrayCell():
            return self.visit(ctx.arrayCell())
        elif ctx.ID():
            return Id(ctx.ID().getText())
        elif ctx.fieldAccess():
            return self.visit(ctx.fieldAccess())

    def visitArglist(self, ctx:MiniGoParser.ArglistContext):
        return [self.visit(expr) for expr in ctx.expr()]