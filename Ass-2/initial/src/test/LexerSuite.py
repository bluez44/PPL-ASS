import unittest
from TestUtils import TestLexer

class LexerSuite(unittest.TestCase):
      
    def test_lower_identifier(self):
        """test identifiers"""
        self.assertTrue(TestLexer.checkLexeme("abc := 3","abc,:=,3,<EOF>",101))
    
    def test_wrong_token(self):
        self.assertTrue(TestLexer.checkLexeme("ab?sVN","ab,ErrorToken ?",102))
        
    def test_keyword_var(self):
        """test keyword var"""
        self.assertTrue(TestLexer.checkLexeme("""
        var a string = "Hello";
        var b = "World";""","""var,a,string,=,"Hello",;,var,b,=,"World",;,<EOF>""",103))
        
    def test_keyword_func(self):
        """test keyword func"""
        self.assertTrue(TestLexer.checkLexeme("""func abc () {};""","""func,abc,(,),{,},;,<EOF>""",104))
        
    def test_block_comment(self):
        """test block comment"""
        self.assertTrue(TestLexer.checkLexeme("""
        /*
        This is a block 
            /*
            This is another block
            */ 
        */
        func main() {}
        """, """func,main,(,),{,},;,<EOF>""", 105))
        
    def test_line_comment(self):
        """test line comment"""
        self.assertTrue(TestLexer.checkLexeme("""
        //This is a line comment
        func main() {}
        """, """func,main,(,),{,},;,<EOF>""", 106))
        
    def test_integer(self):
        """test integer"""
        self.assertTrue(TestLexer.checkLexeme("""123 + 0 / 0b101 - 0o456 + 0xAAA""","""123,+,0,/,0b101,-,0o456,+,0xAAA,<EOF>""",107))
        
    def test_float(self):
        """test float"""
        self.assertTrue(TestLexer.checkLexeme("""123.123 + 0.12e-4""","""123.123,+,0.12e-4,<EOF>""",108))
        
    def test_string(self):
        """test string"""
        self.assertTrue(TestLexer.checkLexeme("""var str string = "Hello World";""","""var,str,string,=,"Hello World",;,<EOF>""",109))
        
    def test_boolean(self):
        """test boolean"""
        self.assertTrue(TestLexer.checkLexeme("""var x = true; var y boolean = false;""","""var,x,=,true,;,var,y,boolean,=,false,;,<EOF>""",110))
        
    def test_array(self):
        """test array"""
        self.assertTrue(TestLexer.checkLexeme("""var x [5]int;""","""var,x,[,5,],int,;,<EOF>""",111))
        
    def test_operator(self):
        """test operator"""
        self.assertTrue(TestLexer.checkLexeme("""x += "Hello World"; y := 6;""","""x,+=,"Hello World",;,y,:=,6,;,<EOF>""",112))
        
    def test_struct(self):
        """test struct"""
        self.assertTrue(TestLexer.checkLexeme("""
        type Point struct { 
            x string; 
            y int; 
        };""","""type,Point,struct,{,x,string,;,y,int,;,},;,<EOF>""",113))
        
    def test_interface(self):
        """test interface"""
        self.assertTrue(TestLexer.checkLexeme("""
        type IShape interface {
            getArea(x, y int) float;
        };""","""type,IShape,interface,{,getArea,(,x,,,y,int,),float,;,},;,<EOF>""",114))
        
    def test_if_statement(self):
        """test if statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        if (x > 5) {
            x := 5;
        } else if (x == 6) {
            x := 6;
        } else {
            x := 7;
        };""","""if,(,x,>,5,),{,x,:=,5,;,},else,if,(,x,==,6,),{,x,:=,6,;,},else,{,x,:=,7,;,},;,<EOF>""",115))
        
    def test_for_statement(self):
        """test for statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        for i < 10 {
            x := 5;
        };
        for i := 0; i < 10; i += 1 {
            x := 5;
        };
        for index, value := range [3]int{1,2,3} {
		    fmt.Println(index + value);
	    };""","""for,i,<,10,{,x,:=,5,;,},;,for,i,:=,0,;,i,<,10,;,i,+=,1,{,x,:=,5,;,},;,for,index,,,value,:=,range,[,3,],int,{,1,,,2,,,3,},{,fmt,.,Println,(,index,+,value,),;,},;,<EOF>""",116))
        
    def test_call_statement(self):
        """test call statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        func main() {
            fmt.Println("Hello World");
        };""","""func,main,(,),{,fmt,.,Println,(,"Hello World",),;,},;,<EOF>""",117))
        
    def test_return_statement(self):
        """test return statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        func main() int {
            return 0;
        };""","""func,main,(,),int,{,return,0,;,},;,<EOF>""",118))    
        
    def test_break_statement(self):
        """test break statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        for i < 10 {
            break;
        };""","""for,i,<,10,{,break,;,},;,<EOF>""",119))
        
    def test_continue_statement(self):
        """test continue statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        for i < 10 {
            continue;
        };""","""for,i,<,10,{,continue,;,},;,<EOF>""",120))
    
    def test_continue_statement2(self):
        """test continue statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        for i < 10 {
            continue
        };""","""for,i,<,10,{,continue,;,},;,<EOF>""",121))
    
    def test_nested_block_comment(self):
        """test nested block comment"""
        self.assertTrue(TestLexer.checkLexeme("""
        /* Outer comment
        /* Nested comment */
        */
        func main() {}
        """, """func,main,(,),{,},;,<EOF>""", 122))
        
    def test_unclosed_string(self):
        """test unclosed string"""
        self.assertTrue(TestLexer.checkLexeme(""" "Hello World 
                                              
                                            "  """, """Unclosed string: "Hello World """, 123))
        
    def test_illegal_escape(self):
        """test illegal escape in string"""
        self.assertTrue(TestLexer.checkLexeme(""" "Hello \q" """, """Illegal escape in string: "Hello \q""", 124))
        
    def test_array_initialization(self):
        """test array initialization"""
        self.assertTrue(TestLexer.checkLexeme("""
        var arr [3]int = {1,2,3}
        """, """var,arr,[,3,],int,=,{,1,,,2,,,3,},;,<EOF>""", 125))
        
    def test_2D_array(self):
        """test 2D array"""
        self.assertTrue(TestLexer.checkLexeme("""
        var matrix [2][3]int = {{1,2,3},{4,5,6}};
        """, """var,matrix,[,2,],[,3,],int,=,{,{,1,,,2,,,3,},,,{,4,,,5,,,6,},},;,<EOF>""", 126))
        
    def test_empty_struct(self):
        """test empty struct"""
        self.assertTrue(TestLexer.checkLexeme("""
        type Empty struct {};
        """, """type,Empty,struct,{,},;,<EOF>""", 127))

    def test_unexpected_character(self):
        """test unexpected character"""
        self.assertTrue(TestLexer.checkLexeme(""" var x = 10 @ 20; """, """var,x,=,10,ErrorToken @""", 128))

    def test_string_with_escape_sequences(self):
        """test string with valid escape sequences"""
        self.assertTrue(TestLexer.checkLexeme(""" "Line1\\nLine2\\tTab\\rCarriage\\\\" """, """\"Line1\\nLine2\\tTab\\rCarriage\\\\",<EOF>""", 129))
        
    def test_nested_if_statement(self):
        """test nested if statements"""
        self.assertTrue(TestLexer.checkLexeme("""
        if (x > 5) {
            if (y < 10) {
                return;
            }
        };
        """, """if,(,x,>,5,),{,if,(,y,<,10,),{,return,;,},;,},;,<EOF>""", 130))

    def test_empty_function(self):
        """test empty function"""
        self.assertTrue(TestLexer.checkLexeme("""
        func empty() {};
        """, """func,empty,(,),{,},;,<EOF>""", 131))
        
    def test_operator_combination(self):
        """test operator combinations"""
        self.assertTrue(TestLexer.checkLexeme("""
        x = a * b + c / d - e % f;
        """, """x,=,a,*,b,+,c,/,d,-,e,%,f,;,<EOF>""", 132))
        
    def test_complex_expression(self):
        """test complex expression"""
        self.assertTrue(TestLexer.checkLexeme("""
        result = (a + b) * (c - d) / (e % f);
        """, """result,=,(,a,+,b,),*,(,c,-,d,),/,(,e,%,f,),;,<EOF>""", 133))

    def test_struct_with_methods(self):
        """test struct with method"""
        self.assertTrue(TestLexer.checkLexeme("""
        type Person struct {
            name string;
            age int;
        }
        func (p Person) GetName() string {
            return p.name;
        };
        """, """type,Person,struct,{,name,string,;,age,int,;,},;,func,(,p,Person,),GetName,(,),string,{,return,p,.,name,;,},;,<EOF>""", 134))

    def test_invalid_number(self):
        """test invalid number format"""
        self.assertTrue(TestLexer.checkLexeme(""" 0123 """, """0,123,<EOF>""", 135))

    def test_logical_operators(self):
        """test logical operators"""
        self.assertTrue(TestLexer.checkLexeme("""
        if (a && b || !c) {};
        """, """if,(,a,&&,b,||,!,c,),{,},;,<EOF>""", 136))

    def test_function_with_parameters(self):
        """test function with parameters"""
        self.assertTrue(TestLexer.checkLexeme("""
        func add(x int, y int) int {
            return x + y;
        };
        """, """func,add,(,x,int,,,y,int,),int,{,return,x,+,y,;,},;,<EOF>""", 137))

    def test_return_nil(self):
        """test return nil"""
        self.assertTrue(TestLexer.checkLexeme("""
        func getObject() interface {
            return nil;
        };
        """, """func,getObject,(,),interface,{,return,nil,;,},;,<EOF>""", 138))

    def test_assignment_expressions(self):
        """test assignment expressions"""
        self.assertTrue(TestLexer.checkLexeme("""
        x = 5; y := 10; z += 15;
        """, """x,=,5,;,y,:=,10,;,z,+=,15,;,<EOF>""", 139))

    def test_while_loop(self):
        """test while loop simulation"""
        self.assertTrue(TestLexer.checkLexeme("""
        for (true) {
            x += 1;
        };
        """, """for,(,true,),{,x,+=,1,;,},;,<EOF>""", 140))
        
    def test_logical_expressions(self):
        """test logical expressions"""
        self.assertTrue(TestLexer.checkLexeme("""
        result = (a && b) || (!c && d);
        """, """result,=,(,a,&&,b,),||,(,!,c,&&,d,),;,<EOF>""", 141))

    def test_float_expressions(self):
        """test float expressions"""
        self.assertTrue(TestLexer.checkLexeme("""
        pi = 3.14; value = 1.2e-3;
        """, """pi,=,3.14,;,value,=,1.2e-3,;,<EOF>""", 142))

    def test_increment_decrement(self):
        """test increment and decrement alternative"""
        self.assertTrue(TestLexer.checkLexeme("""
        x += 1; y -= 1;
        """, """x,+=,1,;,y,-=,1,;,<EOF>""", 143))


    def test_ternary_expression(self):
        """test ternary-like expression"""
        self.assertTrue(TestLexer.checkLexeme("""
        result = x > 10 ? "Large" : "Small";
        """, """result,=,x,>,10,ErrorToken ?""", 144))

    def test_invalid_character(self):
        """test invalid character"""
        self.assertTrue(TestLexer.checkLexeme("""
        var x = 10 $;
        """, """var,x,=,10,ErrorToken $""", 145))

    def test_hex_and_octal(self):
        """test hex and octal numbers"""
        self.assertTrue(TestLexer.checkLexeme("""
        hexNum = 0xFF; octNum = 0o77;
        """, """hexNum,=,0xFF,;,octNum,=,0o77,;,<EOF>""", 146))

    def test_multiline_string(self):
        """test multiline string"""
        self.assertTrue(TestLexer.checkLexeme("""
        "This is a 
        multiline string"
        """, """Unclosed string: "This is a """, 147))

    def test_function_returning_struct(self):
        """test function returning struct"""
        self.assertTrue(TestLexer.checkLexeme("""
        func getPoint() Point {
            return Point{1,2};
        };
        """, """func,getPoint,(,),Point,{,return,Point,{,1,,,2,},;,},;,<EOF>""", 148))

    def test_function_call(self):
        """test function call"""
        self.assertTrue(TestLexer.checkLexeme("""
        print("Hello, World");
        """, """print,(,"Hello, World",),;,<EOF>""", 149))

    def test_assignment_with_expressions(self):
        """test assignment with arithmetic expressions"""
        self.assertTrue(TestLexer.checkLexeme("""
        x = (a + b) * c / d;
        """, """x,=,(,a,+,b,),*,c,/,d,;,<EOF>""", 150))

    def test_struct_with_array(self):
        """test struct containing an array"""
        self.assertTrue(TestLexer.checkLexeme("""
        type Matrix struct {
            values [3][3]int;
        };
        """, """type,Matrix,struct,{,values,[,3,],[,3,],int,;,},;,<EOF>""", 151))

    def test_continue_in_loop(self):
        """test continue in loop"""
        self.assertTrue(TestLexer.checkLexeme("""
        for i < 10 {
            if (i % 2 == 0) continue;
            print(i);
        };
        """, """for,i,<,10,{,if,(,i,%,2,==,0,),continue,;,print,(,i,),;,},;,<EOF>""", 152))

    def test_array_with_expressions(self):
        """test array initialization with expressions"""
        self.assertTrue(TestLexer.checkLexeme("""
        arr = [5]{1+1, 2*2, 3-1};
        """, """arr,=,[,5,],{,1,+,1,,,2,*,2,,,3,-,1,},;,<EOF>""", 153))

    def test_boolean_expressions(self):
        """test boolean expressions"""
        self.assertTrue(TestLexer.checkLexeme("""
        result = (x && y) || (!z);
        """, """result,=,(,x,&&,y,),||,(,!,z,),;,<EOF>""", 154))

    def test_long_number(self):
        """test very long number"""
        self.assertTrue(TestLexer.checkLexeme("""
        bigNum = 12345678901234567890;
        """, """bigNum,=,12345678901234567890,;,<EOF>""", 155))

    def test_invalid_float(self):
        """test invalid float"""
        self.assertTrue(TestLexer.checkLexeme("""
        badFloat = 1.2.3;
        """, """badFloat,=,1.2,.,3,;,<EOF>""", 156))

    def test_function_returning_array(self):
        """test function returning array"""
        self.assertTrue(TestLexer.checkLexeme("""
        func getArray() [5]int {
            return [5]{1,2,3,4,5};
        };
        """, """func,getArray,(,),[,5,],int,{,return,[,5,],{,1,,,2,,,3,,,4,,,5,},;,},;,<EOF>""", 157))

    def test_break_statement_inside_loop(self):
        """test break inside loop"""
        self.assertTrue(TestLexer.checkLexeme("""
        for i < 10 {
            if (i == 5) break;
        };
        """, """for,i,<,10,{,if,(,i,==,5,),break,;,},;,<EOF>""", 158))

    def test_multidimensional_array(self):
        """test multidimensional array"""
        self.assertTrue(TestLexer.checkLexeme("""
        var matrix [2][3]float = {{1.1,2.2,3.3}, {4.4,5.5,6.6}};
        """, """var,matrix,[,2,],[,3,],float,=,{,{,1.1,,,2.2,,,3.3,},,,{,4.4,,,5.5,,,6.6,},},;,<EOF>""", 159))

    def test_hex_number(self):
        """test hexadecimal number"""
        self.assertTrue(TestLexer.checkLexeme("""
        var hex = 0x1A3F;
        """, """var,hex,=,0x1A3F,;,<EOF>""", 160))
        
    def test_single_char_string(self):
        """test single character string"""
        self.assertTrue(TestLexer.checkLexeme("""
        var c string = "A";
        """, """var,c,string,=,"A",;,<EOF>""", 161))

    def test_empty_string(self):
        """test empty string"""
        self.assertTrue(TestLexer.checkLexeme("""
        var empty string = "";
        """, """var,empty,string,=,"",;,<EOF>""", 162))

    def test_163(self):
        """test unclosed block comment"""
        self.assertTrue(TestLexer.checkLexeme("""
        /*var a int;*/
        """, """<EOF>""", 163))

    def test_nested_struct(self):
        """test nested struct"""
        self.assertTrue(TestLexer.checkLexeme("""
        type Rectangle struct {
            topLeft Point;
            bottomRight Point;
        };
        """, """type,Rectangle,struct,{,topLeft,Point,;,bottomRight,Point,;,},;,<EOF>""", 164))

    def test_array_of_structs(self):
        """test array of structs"""
        self.assertTrue(TestLexer.checkLexeme("""
        var shapes [10]Rectangle;
        """, """var,shapes,[,10,],Rectangle,;,<EOF>""", 165))

    def test_mixed_operators(self):
        """test mixed operators"""
        self.assertTrue(TestLexer.checkLexeme("""
        result = a * (b + c) / d - e % f;
        """, """result,=,a,*,(,b,+,c,),/,d,-,e,%,f,;,<EOF>""", 166))

    def test_assign_boolean(self):
        """test boolean assignments"""
        self.assertTrue(TestLexer.checkLexeme("""
        var flag1 = true; var flag2 = false;
        """, """var,flag1,=,true,;,var,flag2,=,false,;,<EOF>""", 167))

    def test_return_function(self):
        """test return inside function"""
        self.assertTrue(TestLexer.checkLexeme("""
        func isPositive(x int) boolean {
            return x > 0;
        };
        """, """func,isPositive,(,x,int,),boolean,{,return,x,>,0,;,},;,<EOF>""", 168))

    def test_for_range_loop(self):
        """test for-range loop"""
        self.assertTrue(TestLexer.checkLexeme("""
        for index, value := range arr {
            fmt.Println(index, value);
        };
        """, """for,index,,,value,:=,range,arr,{,fmt,.,Println,(,index,,,value,),;,},;,<EOF>""", 169))

    def test_large_integer(self):
        """test large integer"""
        self.assertTrue(TestLexer.checkLexeme("""
        var bigNum int = 999999999999999;
        """, """var,bigNum,int,=,999999999999999,;,<EOF>""", 170))

    def test_struct_with_method(self):
        """test struct with method"""
        self.assertTrue(TestLexer.checkLexeme("""
        type Circle struct {
            radius float;
        }
        func (c Circle) GetArea() float {
            return 3.14 * c.radius * c.radius;
        };
        """, """type,Circle,struct,{,radius,float,;,},;,func,(,c,Circle,),GetArea,(,),float,{,return,3.14,*,c,.,radius,*,c,.,radius,;,},;,<EOF>""", 171))

    def test_invalid_float_format(self):
        """test invalid float format"""
        self.assertTrue(TestLexer.checkLexeme("""
        var x = 12..34;
        """, """var,x,=,12.,.,34,;,<EOF>""", 172))

    def test_multiple_assignments(self):
        """test multiple assignments"""
        self.assertTrue(TestLexer.checkLexeme("""
        var x, y, z int = 1, 2, 3;
        """, """var,x,,,y,,,z,int,=,1,,,2,,,3,;,<EOF>""", 173))

    def test_math_functions(self):
        """test calling math functions"""
        self.assertTrue(TestLexer.checkLexeme("""
        result = math.sqrt(25);
        """, """result,=,math,.,sqrt,(,25,),;,<EOF>""", 174))

    def test_invalid_character_in_variable(self):
        """test invalid character in variable"""
        self.assertTrue(TestLexer.checkLexeme("""
        var x@ = 10;
        """, """var,x,ErrorToken @""", 175))

    def test_function_with_no_params(self):
        """test function with no parameters"""
        self.assertTrue(TestLexer.checkLexeme("""
        func hello() {
            print("Hello");
        };
        """, """func,hello,(,),{,print,(,"Hello",),;,},;,<EOF>""", 176))

    def test_and_or_expressions(self):
        """test logical AND OR expressions"""
        self.assertTrue(TestLexer.checkLexeme("""
        var a = true && false || true;
        """, """var,a,=,true,&&,false,||,true,;,<EOF>""", 177))

    def test_zero_number(self):
        """test zero as a number"""
        self.assertTrue(TestLexer.checkLexeme("""
        var x = 0;
        """, """var,x,=,0,;,<EOF>""", 178))

    def test_function_with_default_return(self):
        """test function returning default value"""
        self.assertTrue(TestLexer.checkLexeme("""
        func getZero() int {
            return 0;
        };
        """, """func,getZero,(,),int,{,return,0,;,},;,<EOF>""", 179))

    def test_empty_array(self):
        """test empty array initialization"""
        self.assertTrue(TestLexer.checkLexeme("""
        var arr [5]int = {};
        """, """var,arr,[,5,],int,=,{,},;,<EOF>""", 180))

    def test_string_with_escaped_characters(self):
        """test string with escape characters"""
        self.assertTrue(TestLexer.checkLexeme("""
        "Hello\\nWorld\\tTabbed"
        """, """\"Hello\\nWorld\\tTabbed\",;,<EOF>""", 181))

    def test_large_hexadecimal(self):
        """test large hex number"""
        self.assertTrue(TestLexer.checkLexeme("""
        var hexVal = 0xABCDEF;
        """, """var,hexVal,=,0xABCDEF,;,<EOF>""", 182))

    def test_valid_unicode_character(self):
        """test valid unicode character"""
        self.assertTrue(TestLexer.checkLexeme("""
        "Unicode: \\u1234"
        """, """Illegal escape in string: "Unicode: \\u""", 183))

    def test_hex_escape_sequence(self):
        """test hex escape sequence"""
        self.assertTrue(TestLexer.checkLexeme("""
        "Hex escape: \\x1A"
        """, """Illegal escape in string: "Hex escape: \\x""", 184))

    def test_nested_function_calls(self):
        """test nested function calls"""
        self.assertTrue(TestLexer.checkLexeme("""
        func main() {
            print(add(2, multiply(3, 4)));
        };
        """, """func,main,(,),{,print,(,add,(,2,,,multiply,(,3,,,4,),),),;,},;,<EOF>""", 185))

    def test_empty_block(self):
        """test empty block"""
        self.assertTrue(TestLexer.checkLexeme("""
        func doNothing() {};
        """, """func,doNothing,(,),{,},;,<EOF>""", 186))

    def test_function_with_multiple_returns(self):
        """test function with multiple return values"""
        self.assertTrue(TestLexer.checkLexeme("""
        func getCoordinates() (int, int) {
            return 10, 20;
        };
        """, """func,getCoordinates,(,),(,int,,,int,),{,return,10,,,20,;,},;,<EOF>""", 187))

    def test_invalid_identifier(self):
        """test invalid identifier with special character"""
        self.assertTrue(TestLexer.checkLexeme("""
        var @invalid = 5;
        """, """var,ErrorToken @""", 188))

    def test_negative_number(self):
        """test negative number"""
        self.assertTrue(TestLexer.checkLexeme("""
        var x = -10;
        """, """var,x,=,-,10,;,<EOF>""", 189))

    def test_array_access(self):
        """test array access"""
        self.assertTrue(TestLexer.checkLexeme("""
        x = arr[5];
        """, """x,=,arr,[,5,],;,<EOF>""", 190))

    def test_struct_initialization(self):
        """test struct initialization"""
        self.assertTrue(TestLexer.checkLexeme("""
        var p Point = {10, 20};
        """, """var,p,Point,=,{,10,,,20,},;,<EOF>""", 191))

    def test_string_with_mixed_escape(self):
        """test string with mixed escape sequences"""
        self.assertTrue(TestLexer.checkLexeme("""
        "Hello\\nWorld\\tTabbed\\rCarriage"
        """, """\"Hello\\nWorld\\tTabbed\\rCarriage\",;,<EOF>""", 192))

    def test_assign_boolean_expression(self):
        """test boolean expressions in assignment"""
        self.assertTrue(TestLexer.checkLexeme("""
        var result = (x > 5) && (y < 10);
        """, """var,result,=,(,x,>,5,),&&,(,y,<,10,),;,<EOF>""", 193))

    def test_escaped_quote_in_string(self):
        """test escaped quote in string"""
        self.assertTrue(TestLexer.checkLexeme("""
        "She said: \\"Hello\\""
        """, """\"She said: \\\"Hello\\\"\",;,<EOF>""", 194))

    def test_hexadecimal_addition(self):
        """test hexadecimal addition"""
        self.assertTrue(TestLexer.checkLexeme("""
        var sum = 0xA + 0xB;
        """, """var,sum,=,0xA,+,0xB,;,<EOF>""", 195))

    def test_invalid_escape_sequence(self):
        """test invalid escape sequence in string"""
        self.assertTrue(TestLexer.checkLexeme("""
        "Invalid \\q escape"
        """, """Illegal escape in string: \"Invalid \\q""", 196))

    def test_function_call_with_math_expression(self):
        """test function call with math expression"""
        self.assertTrue(TestLexer.checkLexeme("""
        result = add(2, 3 * 4);
        """, """result,=,add,(,2,,,3,*,4,),;,<EOF>""", 197))

    def test_boolean_logical_operations(self):
        """test boolean logical operations"""
        self.assertTrue(TestLexer.checkLexeme("""
        var flag = true || false && !true;
        """, """var,flag,=,true,||,false,&&,!,true,;,<EOF>""", 198))

    def test_invalid_float_without_fraction(self):
        """test invalid float without fraction part"""
        self.assertTrue(TestLexer.checkLexeme("""
        var f = 12.;
        """, """var,f,=,12.,;,<EOF>""", 199))

    def test_array_with_function_call(self):
        """test array initialized with function call"""
        self.assertTrue(TestLexer.checkLexeme("""
        var numbers [3]int = {getValue(), getValue(), getValue()};
        """, """var,numbers,[,3,],int,=,{,getValue,(,),,,getValue,(,),,,getValue,(,),},;,<EOF>""", 100))

    def test_function_with_array_return(self):
        """test function returning an array"""
        self.assertTrue(TestLexer.checkLexeme("""
        func getNumbers() [5]int {
            return [5]{1, 2, 3, 4, 5};
        };
        """, """func,getNumbers,(,),[,5,],int,{,return,[,5,],{,1,,,2,,,3,,,4,,,5,},;,},;,<EOF>""", 99))
        
    def test_auto_semi(self):
        """test function returning an array"""
        self.assertTrue(TestLexer.checkLexeme("""
        type Point struct {
            x string
            y int
        }
        
        y := 3
        x := 2.
        x < y
        if x < y
        var i int
        var i = 3
        var i int = 3
        """, """type,Point,struct,{,x,string,;,y,int,;,},;,y,:=,3,;,x,:=,2.,;,x,<,y,;,if,x,<,y,;,var,i,int,;,var,i,=,3,;,var,i,int,=,3,;,<EOF>""", 98))

    def test_floatlit_valid_cases(self):
        """Test valid FLOATLIT cases"""
        self.assertTrue(TestLexer.checkLexeme("""
        0.123 123.456 999. 0.0 1.0e3 3.14E-2 2.71e+5 10.5E0
        """, "0.123,123.456,999.,0.0,1.0e3,3.14E-2,2.71e+5,10.5E0,;,<EOF>", 97))

    def test_floatlit_valid_large_exponent(self):
        """Test valid FLOATLIT with large exponent"""
        self.assertTrue(TestLexer.checkLexeme("""
        6.02E23
        """, "6.02E23,;,<EOF>", 96))
    
    def test_floatlit_valid_negative_exponent(self):
        """Test valid FLOATLIT with negative exponent"""
        self.assertTrue(TestLexer.checkLexeme("""
        9.81e-3
        """, "9.81e-3,;,<EOF>", 95))
    
    def test_floatlit_missing_fraction(self):
        """Test FLOATLIT with missing fraction part after dot"""
        self.assertTrue(TestLexer.checkLexeme("""
        123.
        """, "123.,;,<EOF>", 94))

    def test_floatlit_missing_integer(self):
        """Test FLOATLIT with missing integer part before dot"""
        self.assertTrue(TestLexer.checkLexeme("""
        .456
        """, ".,456,;,<EOF>", 93))
    
    def test_floatlit_invalid_dot_only(self):
        """Test invalid FLOATLIT containing only a dot"""
        self.assertTrue(TestLexer.checkLexeme("""
        .
        """, ".,<EOF>", 92))
    
    def test_floatlit_invalid_exponent_missing_digits(self):
        """Test FLOATLIT with exponent but missing exponent digits"""
        self.assertTrue(TestLexer.checkLexeme("""
        1.23e
        """, "1.23,e,;,<EOF>", 91))
    
    def test_floatlit_invalid_exponent_missing_sign_digits(self):
        """Test FLOATLIT with exponent and sign but missing digits"""
        self.assertTrue(TestLexer.checkLexeme("""
        4.56E+
        """, "4.56,E,+,<EOF>", 90))
    
    def test_floatlit_invalid_double_dot(self):
        """Test FLOATLIT with two dots (invalid case)"""
        self.assertTrue(TestLexer.checkLexeme("""
        12..34
        """, "12.,.,34,;,<EOF>", 89))
    
    def test_floatlit_invalid_extra_characters(self):
        """Test FLOATLIT with extra invalid characters"""
        self.assertTrue(TestLexer.checkLexeme("""
        1.23abc
        """, "1.23,abc,;,<EOF>", 88))
