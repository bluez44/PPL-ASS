import unittest
from TestUtils import TestParser

class ParserSuite(unittest.TestCase):
    def test_simple_program(self):
        """Simple program: void main() {} """
        input = """func main(){
            putIntLn(4);  
        };"""
        expect = "successful"
        self.assertTrue(TestParser.checkParser(input, expect,201))

    def test_more_complex_program(self):
        """More complex program"""
        input = """func foo () {
            putIntLn(4);
            putIntLn(5);
            putIntLn(6);
        };"""
        expect = "successful"
        self.assertTrue(TestParser.checkParser(input, expect,202))
    
    def test_wrong_miss_close(self):
        """Miss ) void main( {}"""
        input = """func main( {};"""
        expect = "Error on line 1 col 11: {"
        self.assertTrue(TestParser.checkParser(input, expect,203))
        
    def test_wrong_variable(self):
        input = """var int;"""
        expect = "Error on line 1 col 4: int"
        self.assertTrue(TestParser.checkParser(input, expect,204))
        
    def test_wrong_index(self):
        input = """var i ;"""
        expect = "Error on line 1 col 6: ;"
        self.assertTrue(TestParser.checkParser(input, expect,205))
        
    def test_assignment(self):
        input = """
        /* This is a block 
            /*
            This is another block
            */ 
        */
        
        var a string = "Hello" ////This is a line comment
        func main() {
            a := "Hello" + "World";
            b := 1 + 2;
        };"""
        expect = "successful"
        self.assertTrue(TestParser.checkParser(input, expect, 206))
        
    def test_assignment_wrong(self):
        input = """
        var nums = [4]int{1, 2, 3, 4}
        func main(x, y int, a string) int { // x, y are parameters
            nums[0] := 5;
            nums[1] := 6;
            nums[2] := 7;
            nums[3] := 8;
            nums[4] := 9;
            arr := [5]int{1,2,3,4,5};
            return 0;
        }
        """
        expect = "successful"
        self.assertTrue(TestParser.checkParser(input, expect, 207))
        
    def test_vardecl_1(self):
        input = """
        func main() {
            var x boolean = true;
            var y = false;
            person.name := "John";
            person.age := 30;
        }
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 208))
        
    def test_vardecl_2(self):
        input = """
        var x int = 0;
        var y int = 2;
        var z int = 0x01;
        var t int = 0o10;
        var u int = 0b11;
        var a int = 0B01;
        var b int = 0O11;
        var c int = 0X1F;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 209))
        
    def test_vardecl_3(self):
        input = """
        var x float = 0.0;
        var y float = 1.0e2;
        var z float = 1.0e-2;
        var t float = 1.0E-2;
        var u float = 1.0e+2;
        var a float = 1.0E+2;
        var b float = 1.E2;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 210))
        
    def test_vardecl_4(self):
        input = """
        var x string = "Hello";
        var y string = "Hello\\n World";
        var z string = "Hello\\t World";
        var a string = "Hello\\r World";
        var t string = "Hello\\\\ World";
        var u string = "Hello\\" World";
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 211))
        
    def test_vardecl_5(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        var p = Person{name: "Ana", age: 32};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 212))
        
    def test_vardecl_6(self):
        input = """
        var x = [5]int{1,2,3,4,5};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 213))
        
    def test_vardecl_7(self):
        input = """
        var x = [5]int{1,2,3,4,5};
        var y = [5][5]int{{1,2,3,4,5}, {6,7,8,9,10}, {11,12,13,14,15}, {16,17,18,19,20}, {21,22,23,24,25}}
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 214))
        
    def test_vardecl_8(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        var p = [2]Person{Person{name: "John", age: 20}, Person{name: "Alice", age: 25}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 215))
        
    def test_vardecl_9(self):
        input = """
        var x = [5]string{"Hello", "World", "Nothing", "Vietnam", "Hanoi"};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 216))
        
    def test_vardecl_10(self):
        input = """
        var x = [5]float{1., 2.0, 3.0, 4.e10, 5.0};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 217))
        
    def test_vardecl_11(self):
        input = """
        var x = [5]boolean{true, true, true, false, true};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 218))
        
    def test_vardecl_12(self):
        input = """
        type Person struct {
            height float;
            weight float;
        };
        
        var p = [2]Person{Person{height: 1.8, weight: 64.0}, Person{height: 1.8, weight: 54.0}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 219))
        
    def test_vardecl_13(self):
        input = """
        type Person struct {
            phoneNumber [2]string; 
            name string;
        };
        
        var p = [2]Person{Person{phoneNumber: [2]string{"0123456789", "0987654321"}, name: "John"}, Person{phoneNumber: [2]string{"0123456789", "0987654321"}, name: "Alice"}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 220))
        
    def test_vardecl_14(self):
        input = """
        var x = [2][2]string{{"Hello", "World"}, {"Goodbye", "See you"}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 221))
        
    def test_vardecl_15(self):
        input = """
        var x = [2][2]float{{1.0e1, 2.0E-4}, {3.e5, 4.10e-6}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 222))
        
    def test_vardecl_16(self):
        input = """
        var x = [2][2]boolean{{true, false}, {false, true}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 223))
        
    def test_vardecl_17(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        var x = [2][2]Person{{Person{name: "John", age: 0b1111}, Person{name: "Alice", age: 0xF9}}, {Person{name: "Bob", age: 30}, Person{name: "Charlie", age: 0o44}}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 224))
        
    def test_vardecl_18(self):
        input = """
        var x = [2][2][2]int{{{1, 2}, {0b11, 0B100}}, {{0o5, 0O6}, {0x7, 0x8}}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 225))
        
    def test_vardecl_19(self):
        input = """
        var x = [2][2][2]float{{{1., 2.}, {3.4, 4.5e6}}, {{5.6E7, 6.7e-8}, {7.8, 8.9}}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 226))
        
    def test_vardecl_20(self):
        input = """
        var x = [2][2][2]boolean{{{true, false}, {true, false}}, {{true, false}, {true, false}}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 227))
    
    def test_nil_in_comparision(self):
        input = """
        var p int;
        func main() {
            if (p == 0) {
                fmt.Println("p is 0");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 228))
        
    def test_for_statement(self):
        input = """
        func main() {
            x := 100 % 45;
            for x >= 10 {
                fmt.Println(x);
                x := x + 1;
            }
                        
            for i := 0; i < 6; i += 2 {
                putIntLn(i);
            }
            
            var arr = [5]int{1,2,3,4,5};
            for index, value := range arr {
                putIntLn(index);
                putIntLn(value);
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 229))
        
    def test_for_statement_1(self):
        input = """
        func main() {
            for i := 1; i <= 6; i*=2 {
                putIntLn(i);
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 230))
        
    def test_for_statement_2(self):
        input = """
        func main() {
            i := 20;
            for i <= 9 {
                putIntLn(i);
                i /= 2;
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 231))
        
    def test_for_statement_3(self):
        input = """
        func main() int {
            var arr = [5]int{1,2,3,4,5};
            for index, value := range arr {
                putIntLn(index);
                putIntLn(value);
            };
            return 0;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 232))
        
    def test_for_statement_4(self):
        input = """
        func main() {
            i := 15;
            for i >= 0 {
                putIntLn(i);
                i -= 2;
                if (i <= 5) {
                    break;
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 233))
        
    def test_for_statement_5(self):
        input = """
        func main() {
            arr := [4]string{"Hello", "World", "Goodbye", "Nothing"};
            for _, value := range arr {
                putStringLn(value);
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 234))
        
    def test_for_statement_6(self):
        input = """
        func main() {
            var i = [2][2]int{{1, 2}, {3, 4}};
            for _, value := range i {
                for _, v := range value {
                    putIntLn(v);
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 235))
        
    def test_for_statement_7(self):
        input = """
        func main() {
            var i = [2][2]string{{"Hello", "World"}, {"Goodbye", "Vietnam"}};
            for _, value := range i {
                for _, v := range value {
                    putStringLn(v);
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 236))
        
    def test_for_statement_8(self):
        input = """
        func main() int {
            var i = [2][2]float{{1.0, 2.0}, {3.0, 4.0}};
            for _, value := range i {
                for _, v := range value {
                    putFloatLn(v);
                    if (v == 3.0) {
                        if (v * 3 == 0.6) {
                            break;
                        } else if (v * 3 == 0.8) {
                            fmt.Println("v * 3 is equal to 0.8");
                        } else if (v * 3 <= 0.8) {
                            if (v * 3 >= 0.8) {
                                fmt.Println("v * 3 is not equal to 0.8");
                            } else {
                                continue;
                            };
                            fmt.Println("v * 3 is not equal to 0.8");
                        } else {
                            continue;
                        };
                    };
                };
            };
            return 0;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 237))
        
    def test_for_statement_9(self):
        input = """
        func main() {
            var i = [2][2]boolean{{true, false}, {false, true}};
            for _, value := range i {
                for _, v := range value {
                    putBoolLn(v);
                }
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 238))
        
    def test_for_statement_10(self):
        input = """
        func main() {
            var i = [2][2]boolean{{true, false}, {false, true}};
            for _, value := range i {
                for _, v := range value {
                    if (v) {
                        fmt.Println("true");
                    } else {
                        fmt.Println("false");
                    };
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 239))
        
    def test_if_statement(self):
        input = """
        func main() {
            x := 30;
            if (x >= 15) {
                putIntLn(x);
            } else if (x == 15) {
                fmt.Println("x is equal to 15");
            } else {
                fmt.Println("x is greater than 15");
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 240))
        
    def test_if_statement_1(self):
        input = """
        func main() {
            x := -12;
            if (x <= 10) {
                putIntLn(x);
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 241))
        
    def test_if_statement_2(self):
        input = """
        func main() {
            x := -12;
            if (x < 12) {
                putIntLn(x);
            } else {
                fmt.Println("x is greater than 12");
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 242))
        
    def test_if_statement_3(self):
        input = """
        func main() {
            x := 12;
            if (x < 12) {
                putIntLn(x);
            } else if (x == 12) {
                putStringLn("x is equal to 12");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 243))
        
    def test_if_statement_4(self):
        input = """
        func main() {
            x := 12;
            if (x < 12) {
                putIntLn(x);
            } else if (x == 12) {
                putStringLn("x is equal to 12");
            } else {
                putStringLn("x is greater than 12");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 244))
        
    def test_if_statement_5(self):
        input = """
        func main() {
            x := 12;
            y := 22;
            if (x <= y) {
                putStringLn("x is less than y");
            } else {
                putStringLn("x is greater than y");
            }  
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 245))
        
    def test_if_statement_6(self):
        input = """
        func main() {
            x := 5;
            y := 5;
            if (x < y) {
                putStringLn("x is less than y");
            } else if (x == y) {
                putStringLn("x is equal to y");
            } else {
                putStringLn("x is greater than y");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 246))
        
    def test_if_statement_7(self):
        input = """
        func main() {
            x := 10;
            y := 20;
            if (x == 10) {
                if (y == 20) {
                    putStringLn("x is 10 and y is 20");
                } else {
                    putStringLn("x is 10 and y is not 20");
                }
            } else {
                putStringLn("x is not 1");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 247))
        
    def test_if_statement_8(self):
        input = """
        func main() {
            x := 1;
            y := 2;
            z := 3;
            if (x == 1) {
                if (y == 2) {
                    if (z == 3) {
                        putStringLn("x is 1, y is 2 and z is 3");
                    } else if (z < 3) {
                        putStringLn("z is less than 3");
                    } else {
                        putStringLn("z is greater than 3");
                    }
                } else {
                    putStringLn("y is not 2");
                }
            } else {
                putStringLn("x is not 1");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 248))
        
    def test_if_statement_9(self):
        input = """
        func main() {
            x := 4;
            y := 5;
            z := 9;
            if (x + y == z) {
                putStringLn("x + y is equal to z");
            } else {
                putStringLn("x + y is not equal to z");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 249))
        
    def test_if_statement_10(self):
        input = """
        func main() {
            x := 4;
            y := 5;
            z := 9;
            if (x + y == z) {
                putStringLn("x + y is equal to z");
            } else if (x - y == z) {
                putStringLn("x - y is equal to z");
            } else {
                putStringLn("x + y is not equal to z and x - y is not equal to z");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 250))
        
    def test_complex_1(self):
        input = """
        func main() {
            var x int;
            x := 1;
            y := 2;
            if (x < y) {
                putStringLn("x is less than y");
            } else {
                putStringLn("x is greater than y");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 251))
        
    def test_complex_2(self):
        input = """
        func main() {
            var x int;
            x := 1;
            y := 2;
            if (x < y) {
                putStringLn("x is less than y");
            } else if (x == y) {
                putStringLn("x is equal to y");
            } else {
                putStringLn("x is greater than y");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 252))
        
    def test_complex_3(self):
        input = """
        func main() {
            var x int;
            x := 1;
            y := 2;
            for i := 0; i < 10; i+=1 {
                putIntLn(i);
            }
            for x < 10 {
                putIntLn(x);
                x := x + 1;
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 253))
        
    def test_complex_4(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        type Action interface {
            Run();
        };
        func (p Person) Run() {
            putStringLn(p.name + " is running");
        };
        func main() {
            var p Person;
            p.name := "John";
            p.age := 20;
            p.Run();
            q := Person{name: "Alice", age: 25};
        };        
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 254))
        
    def test_complex_5(self):
        input = """
        func main() {
            var arr = [5]int{1,2,3,4,5};
            for index, value := range arr {
                putIntLn(index);
                putIntLn(value);
            }
        };        
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 255))
        
    def test_complex_6(self):
        input = """
        func main() {
            var arr = [5]int{1,2,3,4,5};
            for index, value := range arr {
                putIntLn(index);
                putIntLn(value);
            }
            var x int;
            x := 1;
            y := 2;
            if (x < y) {
                putStringLn("x is less than y");
            } else if (x == y) {
                putStringLn("x is equal to y");
            } else {
                putStringLn("x is greater than y");
            }
        };     
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 256))
        
    def test_complex_7(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        type Action interface {
            Run(x int, y float) int;
        };
        
        func (p Person) Run(x int, y float) int {
            putStringLn(p.name + " is running");
            return x + y;
        };
        
        func foo() int {
            return 1;
        };
        
        func main() {
            var x int = 10;
            var t float = 1.04e-2;
            
            var arr = [1][5]int{1,2,3,4,5};
            
            p := Person{name: "John", age: 20};
            
            fmt.Println((p.Run(1, x * (y / 4)) + foo()) + arr[0] * y + (x - y) / 2);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 257))
        
    def test_complex_8(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        func (p Person) Run(x int, y float) int {
            putStringLn(p.name + " is running");
            return x + y;
        };
        
        func foo() int {
            fmt.Println("Hello");
            return 1;
        };
        
        func main() {
            var x int = 10;
            var y float = 12.e-2;
            
            arr := [1][2]Person{ { Person{name: "John", age: 20}, Person{name: "Alice", age: 25} } };
            
            fmt.Println(arr[0][0].Run(1, x * (y / 4)) + arr[0][1].Run(2, x * (y / 4)));

            foo();
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 258))
        
    def test_complex_9(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        func (p Person) Run(x int, y float) int {
            putStringLn(p.name + " is running");
            return x + y;
        };
        
        func foo() int {
            fmt.Println("Hello");
            return 1;
        };
        
        func main() {
            arr := [1][2]Person{ { Person{name: "John", age: 30}, Person{name: "Alice", age: 25} } };
            
            fmt.Println(arr[0][0].Run(arr[0][1].Run(1, 2), x * (y / 4)) + arr[0][1].Run(arr[0][1].Run(1, 2), x * (y / 4)));

            foo();
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 259))
        
    def test_complex_10(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        func (p Person) Run(x int, y float) int {
            putStringLn(p.name + " is running");
            return x + y;
        };
        
        func foo() int {
            fmt.Println("Hello");
            return 1;
        };
        
        func main() {
            arr := [1][2]Person{ { Person{name: "John", age: 40}, Person{name: "Alice", age: 25} } };
            arr[0][0] += 30;
            fmt.Println(arr[0][0].Run(1, arr[0][1].age) + arr[0][1].Run(2, arr[0][1].age));

            foo();
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 260))
        
    def test_funcdecl_1(self):
        input = """
        func foo() {
            putStringLn("Hello");
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 261))
        
    def test_funcdecl_2(self):
        input = """
        func foo(x int, y float) {
            putStringLn("Hello");
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 262))
        
    def test_funcdecl_3(self):
        input = """
        func foo(x int, y float) int {
            putStringLn("Hello");
            return x + y;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 263))
        
    def test_funcdecl_4(self):
        input = """
        func foo(x int y float) int {
            putStringLn("Hello");
            return x + y;
        };
        
        func bar() {
            putStringLn("World");
        };
        """
        expected = "Error on line 2 col 23: y"
        self.assertTrue(TestParser.checkParser(input, expected, 264))
        
    def test_funcdecl_5(self):
        input = """
        func foo(x int, y float) int {
            putStringLn("Hello");
            return x + y;
        };
        
        func bar() {
            putStringLn("World");
        };
        
        func main() {
            foo(1, 2.0);
            bar();
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 265))
        
    def test_funcdecl_6(self):
        input = """
        func foo(x, y float, z string) int {
            putStringLn(z);
            return x + y;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 266))
        
    def test_funcdecl_7(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        func foo(z string, p Person) int {
            putStringLn(z + p.name);
            return p.age;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 267))
        
    def test_funcdecl_8(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        func foo(z string, p Person) int {
            i := 0;
            for i < p.age {
                putStringLn(z + p.name);
                i += 1;
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 268))
        
    def test_funcdecl_9(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        func foo(p, q Person) int {
            i := 0;
            for i < p.age {
                putStringLn(p.name + q.name);
                i += 1;
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 269))
        
    def test_funcdecl_10(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        func foo(p, q Person) int {
            i := 0;
            if (p.age < q.age) {
                putStringLn(p.name + " is younger than " + q.name);
            } else {
                putStringLn(p.name + " is older than " + q.name);
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 270))
        
    def test_constdecl_1(self):
        input = """
        const x = 1;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 271))
        
    def test_constdecl_2(self):
        input = """
        const x = 1;
        const y = 2;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 272))
        
    def test_constdecl_3(self):
        input = """
        const x = 1;
        const y = 2;
        const z = 3;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 273))
        
    def test_constdecl_4(self):
        input = """
        const x = 1;
        const y = "Hello";
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 274))
        
    def test_constdecl_5(self):
        input = """
        const x = 1;
        const y = 2.0;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 275))
        
    def test_constdecl_6(self):
        input = """
        const x = 1;
        const y = true;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 276))
        
    def test_constdecl_7(self):
        input = """
        const x = 1;
        const y = false;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 277))
        
    def test_constdecl_8(self):
        input = """
        const x = 1;
        const y = 2;
        const z = x + y;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 278))
        
    def test_constdecl_9(self):
        input = """
        const x = 1;
        const y = 2;
        const z = x * y;
        const t = x - y;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 279))
        
    def test_constdecl_10(self):
        input = """
        const x = true;
        func main() {
            if (x) {
                putStringLn("x is true");
            } else {
                putStringLn("x is false");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 280))
        
    def test_interface_1(self):
        input = """
        type Action interface {
            Run();
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 281))
        
    def test_interface_2(self):
        input = """
        type Action interface {
            Run();
            Walk();
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 282))
        
    def test_interface_3(self):
        input = """
        type Action interface {
            Run();
            Walk(distance float);
            Jump(height float);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 283))
        
    def test_interface_4(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        type Action interface {
            Run();
        };
        
        func (p Person) Run() {
            putStringLn(p.name + " is running");
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 284))
        
    def test_interface_5(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        type Action interface {
            Run();
            Walk(distance float);
            Jump(height float);
        };
        
        func (p Person) Run() {
            putStringLn(p.name + " is running");
        };
        
        func (p Person) Walk(distance float) {
            putStringLn(p.name + " is walking " + distance + " meters");
        };
        
        func (p Person) Jump(height float) {
            putStringLn(p.name + " is jumping " + height + " meters");
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 285))
        
    def test_interface_6(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        type Action interface {
            Run();
            Walk(distance float);
            Jump(height float);
        };
        
        func (p Person) Run() {
            putStringLn(p.name + " is running");
        };
        
        func (p Person) Walk(distance float) {
            putStringLn(p.name + " is walking " + distance + " meters");
        };
        
        func (p Person) Jump(height float) {
            putStringLn(p.name + " is jumping " + height + " meters");
        };
        
        func main() {
            var p Person;
            p.name := "John";
            p.age := 20;
            p.Run();
            p.Walk(10.0);
            p.Jump(2.0);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 286))
        
    def test_interface_7(self):
        input = """
        type Shape interface {
            Area() float;
        };
        
        type Action interface {
            Run();
            Walk(distance float);
            Jump(height float);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 287))
        
    def test_interface_8(self):
        input = """
        type Shape interface {
            Area( float;
        };
        
        type Circle struct {
            radius float;
        };
        
        func (c Circle) Area() float {
            return 3.14 * c.radius * c.radius;
        };
        """
        expected = "Error on line 3 col 18: float"
        self.assertTrue(TestParser.checkParser(input, expected, 288))
        
    def test_interface_9(self):
        input = """
        type Shape interface {
            Area() float;
        };
        
        type Circle struct {
            radius float;
        };
        
        func (c Circle) Area() float {
            return 3.14 * c.radius * c.radius;
        };
        
        func main() {
            var c Circle;
            c.radius := 10.0;
            putFloatLn(c.Area());
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 289))
        
    def test_interface_10(self):
        input = """
        type Shape interface {
            Area() float;
        };
        
        type Circle struct {
            radius float;
        };
        
        func (c Circle) Area() float {
            return 3.14 * c.radius * c.radius;
        };
        
        type Rectangle struct {
            width float;
            height float;
        };
        
        func (r Rectangle) Area() float {
            return r.width * r.height;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 290))
        
    def test_main_1(self):
        input = """
        func main() {
            putStringLn("Hello World");
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 291))
        
    def test_main_2(self):
        input = """
        func main() {
            arr := [5]string{"Hello", "World", "Vietnam", "Hanoi"};
            for _, value := range arr {
                putStringLn(value);
                
                if (value == "Vietnam") {
                    putStringLn("Vietnam is a beautiful country");
                } else if (value == "Hanoi") {
                    putStringLn("Hanoi is the capital of Vietnam");
                } else if (value == "Hanoi") {
                    putStringLn("Hanoi is the capital of Vietnam");
                } else {
                    continue;
                };
            };
            a[2][3] := b[2] + 1;
            person.name := "John";
            person.age := 30;
            arr := [3]int{10, 20, 30}
            marr := [2][3]int{{1, 2, 3}, {4, 5, 6}}
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 292))
        
    def test_main_3(self):
        input = """
        func main() {
            var x int = 10;
            var y float = 2.0;
            var z string = "Hello";
            var t boolean = true;
            
            putIntLn(x);
            putFloatLn(y);
            putStringLn(z);
            PutBoolLn(t);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 293))
        
    def test_main_4(self):
        input = """
        func main() {
            var x int = 10;
            var y float = 2.0;
            var z string = "Hello";
            var t boolean = true;
            
            putIntLn(x);
            putFloatLn(y);
            putStringLn(z);
            PutBoolLn(t);
            
            if (t) {
                putStringLn("t is true");
            } else {
                putStringLn("t is false");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 294))
        
    def test_main_5(self):
        input = """
        func main() {
            var x int = 10;
            var y float = 2.0;
            var z string = "Hello";
            var t boolean = true;
            
            for i := 0; i < 10; i+=1 {
                putIntLn(i);
                if (i = x) {
                    break;
                }
            }
        };
        """
        expected = "Error on line 10 col 22: ="
        self.assertTrue(TestParser.checkParser(input, expected, 295))
        
    def test_main_6(self):
        input = """
        func foo(x int, y float) int {
            return x + y;
        };
        func main() {
            x := 1;
            y := 2.5;
            
            putFloatLn(foo(x, y));
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 296))
        
    def test_main_7(self):
        input = """
        func foo(x int, y float) int {
            return x + y;
        };
        func main() {
            x := 1;
            y := 2.5;
            
            if (x + y == foo(x, y)) {
                putStringLn("x + y is equal to foo(x, y)");
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 297))
        
    def test_main_8(self):
        input = """
        func main() {
            x := 1;
            y := 2;
            
            for x < y {
                putIntLn(x);
                x += 1;
                
                if (x == y / 2) {
                    continue;
                }
            }
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 298))
        
    def test_main_9(self):
        input = """
        func main() {
            x := 1;
            y := 2;
            
            for x < y {
                putIntLn(x);
                x += 1;
                
                if (x == y / 2) {
                    if (x == 1 {
                        break;
                        z := 5;
                        if (x == z) {
                            putStringLn("x is 2");
                        }
                    } else {
                        continue;
                    }
                }
            }
        };
        """
        expected = "Error on line 11 col 31: {"
        self.assertTrue(TestParser.checkParser(input, expected, 299))
        
    def test_main_10(self):
        input = """
        func main() {
            println("End of program");            
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 300))