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

# * ---------------------------------- Vardecl test ----------------------------------
    def test_more_complex_program(self):
        """More complex program"""
        input = """var x [5][y]int;"""
        expect = str(Program([VarDecl('x',ArrayType([IntLiteral(5),Id('y')],IntType()),None)]))
        self.assertTrue(TestAST.checkASTGen(input,expect,307))
        
    def test_more_complex_program2(self):
        """More complex program"""
        input = """var x float;"""
        expect = str(Program([VarDecl('x',FloatType(),None)]))
        self.assertTrue(TestAST.checkASTGen(input,expect,308))
        
    def test_more_complex_program3(self):
        """More complex program"""
        input = """var x float; var z [5]float = [5]float{1.,2.,3.,4.,5.};"""
        expect = str(Program([VarDecl('x',FloatType(),None),VarDecl('z',ArrayType([IntLiteral(5)],FloatType()),ArrayLiteral([IntLiteral(5)],FloatType(),[FloatLiteral('1.'),FloatLiteral('2.'),FloatLiteral('3.'),FloatLiteral('4.'),FloatLiteral('5.')]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,309))
        
    def test_more_complex_program4(self):
        """More complex program"""
        input = """var y float = 3.4; var t float = 1.;"""
        expect = str(Program([VarDecl('y',FloatType(),FloatLiteral('3.4')),VarDecl('t',FloatType(),FloatLiteral('1.'))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,310))
        
    def test_more_complex_program5(self):
        """More complex program"""
        input = """var x = 3.4; var z = 1.;"""
        expect = str(Program([VarDecl('x',None,FloatLiteral('3.4')),VarDecl('z',None,FloatLiteral('1.'))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,311))
    
    def test_call_without_parameter(self):
        """More complex program"""
        input = """func main () {}; var x int ;"""
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([])),VarDecl("x",IntType(),None)]))
        self.assertTrue(TestAST.checkASTGen(input,expect,312))
# * ---------------------------------- Vardecl test ----------------------------------
   
# * ---------------------------------- Constdecl test ----------------------------------
    def test_constdecl(self):
        """More complex program"""
        input = """const x int = 1;"""
        expect = str(Program([ConstDecl('x',IntType(),IntLiteral(1))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,313))
        
    def test_constdecl2(self):
        """More complex program"""
        input = """const x = 1;"""
        expect = str(Program([ConstDecl('x',None,IntLiteral(1))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,314))
        
    def test_constdecl3(self):
        """More complex program"""
        input = """const x = 1; const y float = 1.2;"""
        expect = str(Program([ConstDecl('x',None,IntLiteral(1)),ConstDecl('y',FloatType(),FloatLiteral(1.2))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,315))
        
    def test_constdecl4(self):
        """More complex program"""
        input = """func main () {}; const x int = 1 ;"""
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([])),ConstDecl('x',IntType(),IntLiteral(1))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,316))

    def test_constdecl5(self):
        """More complex program"""
        input = """var y = 2; const x int = 1 ;"""
        expect = str(Program([VarDecl('y',None,IntLiteral(2)),ConstDecl('x',IntType(),IntLiteral(1))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,317))
        
    def test_constdecl5(self):
        """More complex program"""
        input = """
        var y = 2 + 3; 
        const x int = 1 - 3;
        """
        expect = str(Program([VarDecl('y',None,BinaryOp('+',IntLiteral(2),IntLiteral(3))),ConstDecl('x',IntType(),BinaryOp('-',IntLiteral(1),IntLiteral(3)))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,318))
    
    def test_constdecl6(self):
        """More complex program"""
        input = """
        var y = 2 + -3; 
        const x int = 1 - -3.7;
        const z float = -3.7;
        """
        expect = str(Program([VarDecl('y',None,BinaryOp('+',IntLiteral(2),UnaryOp('-',IntLiteral(3)))),ConstDecl('x',IntType(),BinaryOp('-',IntLiteral(1),UnaryOp('-',FloatLiteral(3.7)))),ConstDecl('z',FloatType(),UnaryOp('-',FloatLiteral(3.7)))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,319))
        
    def test_constdecl7(self):
        """More complex program"""
        input = """
        var y = 2 + 3; 
        const x [5][5]int = [5][5]int{
            {1,1,1,1,1},
            {2,2,2,2,2},
            {3,3,3,3,3},
            {4,4,4,4,4},
            {5,5,5,5,5}};
        """
        expect = str(Program([VarDecl('y',None,BinaryOp('+',IntLiteral(2),IntLiteral(3))),ConstDecl('x',ArrayType([IntLiteral(5),IntLiteral(5)],IntType()),ArrayLiteral([IntLiteral(5),IntLiteral(5)],IntType(),[[IntLiteral(1),IntLiteral(1),IntLiteral(1),IntLiteral(1),IntLiteral(1)],[IntLiteral(2),IntLiteral(2),IntLiteral(2),IntLiteral(2),IntLiteral(2)],[IntLiteral(3),IntLiteral(3),IntLiteral(3),IntLiteral(3),IntLiteral(3)],[IntLiteral(4),IntLiteral(4),IntLiteral(4),IntLiteral(4),IntLiteral(4)],[IntLiteral(5),IntLiteral(5),IntLiteral(5),IntLiteral(5),IntLiteral(5)]]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,320))

# * ---------------------------------- Constdecl test ----------------------------------

# * ---------------------------------- MethodDecl test ----------------------------------

    def test_methodDecl(self):
        """More complex program"""
        input = """
        func (c Calculator) Add(x int) int {
        }
        func (d Dog) Hunt(x string) {
        }
        """
        expect = str(Program([MethodDecl('c',Id('Calculator'),FuncDecl('Add',[ParamDecl('x',IntType())],IntType(),Block([]))),MethodDecl('d',Id('Dog'),FuncDecl('Hunt',[ParamDecl('x',StringType())],VoidType(),Block([])))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,321))

# * ---------------------------------- MethodDecl test ----------------------------------

# * ---------------------------------- Interface test ----------------------------------

    def test_interface(self):
        """More complex program"""
        input = """
        type Calculator interface {
            Add(x, y int) int;
            Subtract(a, b float, c int) float;
            Reset();
            SayHello(name string);
        }
        """
        expect = str(Program([InterfaceType('Calculator',[Prototype('Add',[IntType(),IntType()],IntType()),Prototype('Subtract',[FloatType(),FloatType(),IntType()],FloatType()),Prototype('Reset',[],VoidType()),Prototype('SayHello',[StringType()],VoidType())])]))
        self.assertTrue(TestAST.checkASTGen(input,expect,321))

# * ---------------------------------- Interface test ----------------------------------

# * ---------------------------------- Assignment test ----------------------------------
    def test_assignment(self):
        """More complex program"""
        input = """
        func main() {
            person[2].name := "John";
            a[3][2] := b[5] + 5 + 3;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(FieldAccess(ArrayCell(Id('person'),[IntLiteral(2)]),'name'),StringLiteral("\"John\"")),Assign(ArrayCell(Id('a'),[IntLiteral(3),IntLiteral(2)]),BinaryOp('+',BinaryOp('+',ArrayCell(Id('b'),[IntLiteral(5)]),IntLiteral(5)),IntLiteral(3)))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,322))
        
    def test_assignment2(self):
        """More complex program"""
        input = """
        func main() {
            a := 0b1010;
            var x float = 1.;
            var y float = 1.3e3;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(Id('a'),IntLiteral('0b1010')),VarDecl('x',FloatType(),FloatLiteral('1.')),VarDecl('y',FloatType(),FloatLiteral('1.3e3'))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,323))
        
    def test_assignment3(self):
        """More complex program"""
        input = """
        func main() {
            a := 0o0234;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(Id('a'),IntLiteral('0o0234'))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,324)) 
# * ---------------------------------- Assignment test ----------------------------------

# * ---------------------------------- Struct test ----------------------------------

    def test_struct(self):
        """More complex program"""
        input = """
        func main() {
            var x person = person{ name: "John", age: 20 };
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,325)) 

# * ---------------------------------- Struct test ----------------------------------

# * ---------------------------------- For test ----------------------------------

    def test_for(self):
        """More complex program"""
        input = """
        func main() {
            for i < 10 {
                var x person = person{ name: "John", age: 20 };
                y := 5;
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([ForBasic(BinaryOp('<',Id('i'),IntLiteral('10')),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))])),Assign(Id('y'),IntLiteral('5'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,326)) 
        
    def test_for2(self):
        """More complex program"""
        input = """
        func main() {
            for i := 0; i < 10; i += 1 {
                var x person = person{ name: "John", age: 20 };
                y := 5;
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([ForStep(Assign(Id('i'),IntLiteral('0')),BinaryOp('<',Id('i'),IntLiteral('10')),Assign(Id('i'),BinaryOp('+=',Id('i'),IntLiteral(1))),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))])),Assign(Id('y'),IntLiteral('5'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,327)) 

    def test_for3(self):
        """More complex program"""
        input = """
        func main() {
            for var i int = 0; i < 10; i += 1 {
                var x person = person{ name: "John", age: 20 };
                y := 5;
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([ForStep(VarDecl('i',IntType(),IntLiteral('0')),BinaryOp('<',Id('i'),IntLiteral('10')),Assign(Id('i'),BinaryOp('+=',Id('i'),IntLiteral('1'))),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))])),Assign(Id('y'),IntLiteral('5'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,328)) 
        
    def test_for4(self):
        """More complex program"""
        input = """
        func main() {
            arr := [3]int{10, 20, 30}
            for index, value := range arr {
                var x person = person{ name: "John", age: 20 };
                y := 5;
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(Id('arr'),ArrayLiteral([IntLiteral('3')],IntType(),[IntLiteral('10'),IntLiteral('20'),IntLiteral('30')])),ForEach(Id('index'),Id('value'),Id('arr'),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))])),Assign(Id('y'),IntLiteral('5'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,329)) 
        
    def test_for5(self):
        """More complex program"""
        input = """
        func main() {
            for index, value := range [3]int{10, 20, 30} {
                var x person = person{ name: "John", age: 20 };
                y := 5;
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([ForEach(Id('index'),Id('value'),ArrayLiteral([IntLiteral('3')],IntType(),[IntLiteral('10'),IntLiteral('20'),IntLiteral('30')]),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))])),Assign(Id('y'),IntLiteral('5'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,330)) 
        
    def test_for6(self):
        """More complex program"""
        input = """
        func main() {
            arr := [3]int{10, 20, 30}
            for _, value := range arr {
            
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(Id('arr'),ArrayLiteral([IntLiteral('3')],IntType(),[IntLiteral('10'),IntLiteral('20'),IntLiteral('30')])),ForEach(Id('_'),Id('value'),Id('arr'),Block([]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,331)) 
    
# * ---------------------------------- For test ----------------------------------

# * ---------------------------------- Break/Continue test ----------------------------------

    def test_break_continue(self):
        """More complex program"""
        input = """
        func main() {
            break;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Break()]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,332))
        
    def test_break_continue2(self):
        """More complex program"""
        input = """
        func main() {
            continue;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Continue()]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,333))

# * ---------------------------------- Break/Continue test ----------------------------------

# * ---------------------------------- Return test ----------------------------------

    def test_return(self):
        """More complex program"""
        input = """
        func main() {
            return 0;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Return(IntLiteral('0'))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,334))
        
    def test_return2(self):
        """More complex program"""
        input = """
        func main() {
            return 3 + 4;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Return(BinaryOp('+',IntLiteral('3'),IntLiteral('4')))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,335))
        
    def test_return3(self):
        """More complex program"""
        input = """
        func main() {
            arr := [3]int{10, 20, 30};
            return arr;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(Id('arr'),ArrayLiteral([IntLiteral('3')],IntType(),[IntLiteral('10'),IntLiteral('20'),IntLiteral('30')])),Return(Id('arr'))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,336))
        
    def test_return4(self):
        """More complex program"""
        input = """
        func main() {
            return [3]int{10, 20, 30};
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Return(ArrayLiteral([IntLiteral('3')],IntType(),[IntLiteral('10'),IntLiteral('20'),IntLiteral('30')]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,337))
        
    def test_return5(self):
        """More complex program"""
        input = """
        func main() {
            return -10;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Return(UnaryOp('-',IntLiteral('10')))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,338))

# * ---------------------------------- Return test ----------------------------------

# * ---------------------------------- FuncCall test ----------------------------------

    def test_funcCall(self):
        """More complex program"""
        input = """
        
        func main() {
            test("Hello", "World");
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([FuncCall('test',[StringLiteral("\"Hello\""),StringLiteral("\"World\"")])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,339))
        
    def test_funcCall2(self):
        """More complex program"""
        input = """
        
        func main() {
            add(3, 4)
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([FuncCall('add',[IntLiteral('3'),IntLiteral('4')])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,340))
        
    def test_funcCall3(self):
        """More complex program"""
        input = """
        func add(a int, b int) int {
            return a + b;
        }
        
        func main() {
            var x = add(3, 4)
        }
        """
        expect = str(Program([FuncDecl('add',[ParamDecl('a',IntType()),ParamDecl('b',IntType())],IntType(),Block([Return(BinaryOp('+',Id('a'),Id('b')))])),FuncDecl('main',[],VoidType(),Block([VarDecl('x',None,FuncCall('add',[IntLiteral('3'),IntLiteral('4')]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,341))

# * ---------------------------------- FuncCall test ----------------------------------

# * ---------------------------------- MethodCall test ----------------------------------

    def test_methodCall(self):
        """More complex program"""
        input = """
        func main() {
            calculator.add(3, 4)
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([MethCall(Id('calculator'),'add',[IntLiteral('3'),IntLiteral('4')])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,342))
        
    def test_methodCall2(self):
        """More complex program"""
        input = """
        func main() {
            a[3].add(3, 4)
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([MethCall(ArrayCell(Id('a'),[IntLiteral('3')]),'add',[IntLiteral('3'),IntLiteral('4')])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,343))
        
    def test_methodCall3(self):
        """More complex program"""
        input = """
        func main() {
            test("hello").add(3, 4)
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([MethCall(FuncCall('test',[StringLiteral("\"hello\"")]),'add',[IntLiteral('3'),IntLiteral('4')])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,344))

# * ---------------------------------- MethodCall test ----------------------------------

# * ---------------------------------- FieldAccess test ----------------------------------

    def test_fieldAccess(self):
        """More complex program"""
        input = """
        func main() {
            person.name := "John";
            person.age := 30;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(FieldAccess(Id('person'),'name'),StringLiteral("\"John\"")),Assign(FieldAccess(Id('person'),'age'),IntLiteral('30'))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,345))

# * ---------------------------------- FieldAccess test ----------------------------------

# * ---------------------------------- StructType test ----------------------------------

    def test_structType(self):
        """More complex program"""
        input = """
         type Person struct {
            name string ;
            age int ;
            isStudent boolean;
            gpa float;
            arr [10]int;
            arr2 [10][10]int;
        }
        """
        expect = str(Program([StructType('Person',[('name',StringType()),('age',IntType()),('isStudent',BoolType()),('gpa',FloatType()),('arr',ArrayType([IntLiteral('10')],IntType())),('arr2',ArrayType([IntLiteral('10'),IntLiteral('10')],IntType()))],[])]))
        self.assertTrue(TestAST.checkASTGen(input,expect,346))

# * ---------------------------------- StructType test ----------------------------------

# * ---------------------------------- ifStmt test ----------------------------------

    def test_ifStmt(self):
        """More complex program"""
        input = """
        func main() {
            if (x > 10) {
                println("x is greater than 10");
            } else if (x == 10) {
                println("x is equal to 10");
            } else {
                println("x is less than 10");
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([If(BinaryOp('>',Id('x'),IntLiteral('10')),Block([FuncCall('println',[StringLiteral("\"x is greater than 10\"")])]),If(BinaryOp('==',Id('x'),IntLiteral('10')),Block([FuncCall('println',[StringLiteral("\"x is equal to 10\"")])]),Block([FuncCall('println',[StringLiteral("\"x is less than 10\"")])])))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,347))

# * ---------------------------------- ifStmt test ----------------------------------
