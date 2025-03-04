import unittest
from TestUtils import TestAST
from AST import *

class ASTGenSuite(unittest.TestCase):
# * ---------------------------------- Function test ----------------------------------
    def test_simple_program(self):
        """Simple program: int main() {} """
        input = """func main() {};"""
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,300))
        
    def test_simple_program2(self):
        """Simple program: int main() {} """
        input = """func main() int {};"""
        expect = str(Program([FuncDecl("main",[],IntType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,301))
        
    def test_simple_program3(self):
        """Simple program: int main() {} """
        input = """func main(x int, y float) {};"""
        expect = str(Program([FuncDecl("main",[ParamDecl('x',IntType()),ParamDecl('y',FloatType())],VoidType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,302))
        
    def test_simple_program4(self):
        """Simple program: int main() {} """
        input = """func main(x, z int, y, c float) {};"""
        expect = str(Program([FuncDecl("main",[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],VoidType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,303))
        
    def test_simple_program5(self):
        """Simple program: int main() {} """
        input = """func main(x, z int, y, c float) float {};"""
        expect = str(Program([FuncDecl("main",[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,304))
    
    def test_simple_program6(self):
        """Simple program: int main() {} """
        input = """
        func main(x, z int, y, c float) float {}; 
        func main(x, z int, y, c float) float {};
        """
        expect = str(Program([FuncDecl('main',[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([])),FuncDecl('main',[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,305))
    
    def test_simple_program7(self):
        """Simple program: int main() {} """
        input = """
        func main(x, z int, y, c float) float {}; 
        func main() {};
        """
        expect = str(Program([FuncDecl('main',[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([])),FuncDecl('main',[],VoidType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,306))

# * ---------------------------------- Function test ----------------------------------

    def test_more_complex_program(self):
        """More complex program"""
        input = """var x float;"""
        expect = str(Program([VarDecl("x",FloatType(),None)]))
        self.assertTrue(TestAST.checkASTGen(input,expect,307))
        
    def test_more_complex_program2(self):
        """More complex program"""
        input = """var x, y float;"""
        expect = str(Program([VarDecl('x',FloatType(), None),VarDecl('y',FloatType(), None)]))
        self.assertTrue(TestAST.checkASTGen(input,expect,308))
        
    def test_more_complex_program3(self):
        """More complex program"""
        input = """var x, y float; var z, t float;"""
        expect = str(Program([VarDecl('x',FloatType(), None),VarDecl('y',FloatType(), None),VarDecl('z',FloatType(), None),VarDecl('t',FloatType(), None)]))
        self.assertTrue(TestAST.checkASTGen(input,expect,309))
    
    def test_call_without_parameter(self):
        """More complex program"""
        input = """func main () {}; var x int ;"""
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([])),VarDecl("x",IntType(),None)]))
        self.assertTrue(TestAST.checkASTGen(input,expect,310))
   