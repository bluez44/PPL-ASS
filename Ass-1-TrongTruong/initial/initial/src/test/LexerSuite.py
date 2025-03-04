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
    
    def test_block_cmt(self):
        """test block cmt"""
        self.assertTrue(TestLexer.checkLexeme("""
        /*
        Start of block comment
            /*
            Another nested comment inside
            */ 
        */
        method start() {}
        """, """method,start,(,),{,},;,<EOF>""", 105))
        
    def test_line_cmt(self):
        """test line cmt"""
        self.assertTrue(TestLexer.checkLexeme("""
        // This is a single-line comment
        method start() {}
        """, """method,start,(,),{,},;,<EOF>""", 106))
        
    def test_int(self):
        """test integer"""
        self.assertTrue(TestLexer.checkLexeme("""123 + 7 / 0b1010 - 0o123 + 0x1A3""","""123,+,7,/,0b1010,-,0o123,+,0x1A3,<EOF>""",107))
        
    def test_float(self):
        """test float"""
        self.assertTrue(TestLexer.checkLexeme("""12.345 + 6.78e-3""","""12.345,+,6.78e-3,<EOF>""",108))
        
    def test_str(self):
        """test string"""
        self.assertTrue(TestLexer.checkLexeme("""let greeting string = \"Hello, World!\";""","""let,greeting,string,=,\"Hello, World!\",;,<EOF>""",109))
        
    def test_bool(self):
        """test boolean"""
        self.assertTrue(TestLexer.checkLexeme("""let x = true; let y bool = false;""","""let,x,=,true,;,let,y,bool,=,false,;,<EOF>""",110))
        
    def test_arr(self):
        """test array"""
        self.assertTrue(TestLexer.checkLexeme("""let numbers [5]num;""","""let,numbers,[,5,],num,;,<EOF>""",111))
        
    def test_op(self):
        """test operators"""
        self.assertTrue(TestLexer.checkLexeme("""x += \"Test\"; y := 20;""","""x,+=,\"Test\",;,y,:=,20,;,<EOF>""",112))
        
    def test_struct(self):
        """test struct"""
        self.assertTrue(TestLexer.checkLexeme("""
        type Point struct { 
            x int; 
            y int; 
        };""","""type,Point,struct,{,x,int,;,y,int,;,},;,<EOF>""",113))

    def test_interface(self):
        """test interface"""
        self.assertTrue(TestLexer.checkLexeme("""
        type IShape interface {
            computeArea(a, b float) float;
        };""","""type,IShape,interface,{,computeArea,(,a,,,b,float,),float,;,},;,<EOF>""",114))
        
    def test_if_statement(self):
        """test if statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        if (y < 10) {
            y := 10;
        } else if (y == 20) {
            y := 20;
        } else {
            y := 30;
        };""","""if,(,y,<,10,),{,y,:=,10,;,},else,if,(,y,==,20,),{,y,:=,20,;,},else,{,y,:=,30,;,},;,<EOF>""",115))
        
    def test_for_statement(self):
        """test for statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        for i < 15 {
            y := 10;
        };
        for i := 1; i < 15; i += 2 {
            y := 15;
        };
        for key, val := range [4]int{4,5,6,7} {
            fmt.Println(key * val);
        };""","""for,i,<,15,{,y,:=,10,;,},;,for,i,:=,1,;,i,<,15,;,i,+=,2,{,y,:=,15,;,},;,for,key,,,val,:=,range,[,4,],int,{,4,,,5,,,6,,,7,},{,fmt,.,Println,(,key,*,val,),;,},;,<EOF>""",116))
        
    def test_call_statement(self):
        """test call statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        func execute() {
            fmt.Println(\"Execution started\");
        };""","""func,execute,(,),{,fmt,.,Println,(,\"Execution started\",),;,},;,<EOF>""",117))
        
    def test_return_statement(self):
        """test return statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        func compute() float {
            return 3.14;
        };""","""func,compute,(,),float,{,return,3.14,;,},;,<EOF>""",118))    
        
    def test_break_statement(self):
        """test break statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        for j < 20 {
            break;
        };""","""for,j,<,20,{,break,;,},;,<EOF>""",119))
        
    def test_continue_statement(self):
        """test continue statement"""
        self.assertTrue(TestLexer.checkLexeme("""
        for j < 20 {
            continue;
        };""","""for,j,<,20,{,continue,;,},;,<EOF>""",120))
    
    def test_nested_block_comment(self):
        """test nested block comment"""
        self.assertTrue(TestLexer.checkLexeme("""
        /* Top comment
        /* Inner level */
        */
        func execute() {}
        """, """func,execute,(,),{,},;,<EOF>""", 121)) 
        
    def test_multi_line_comment(self):
        """test multi-line comment"""
        self.assertTrue(TestLexer.checkLexeme("""
        /* Start of comment
        
        End of comment */
        function start() {}
        """, """function,start,(,),{,},;,<EOF>""", 122))
        
    def test_incomplete_string(self):
        """test incomplete string"""
        self.assertTrue(TestLexer.checkLexeme(""" "Sample Text """, """Unclosed string: "Sample Text """, 123))
        
    def test_invalid_escape_sequence(self):
        """test invalid escape sequence in string"""
        self.assertTrue(TestLexer.checkLexeme(""" "Test \\x" """, """Illegal escape in string: "Test \\x""", 124))
        
    def test_list_declaration(self):
        """test list declaration"""
        self.assertTrue(TestLexer.checkLexeme("""
        var list [4]float = {1.1, 2.2, 3.3, 4.4};
        """, """var,list,[,4,],float,=,{,1.1,,,2.2,,,3.3,,,4.4,},;,<EOF>""", 125))
        
    def test_matrix_declaration(self):
        """test matrix declaration"""
        self.assertTrue(TestLexer.checkLexeme("""
        var grid [3][2]bool = {{true, false}, {false, true}, {true, true}};
        """, """var,grid,[,3,],[,2,],bool,=,{,{,true,,,false,},,,{,false,,,true,},,,{,true,,,true,},},;,<EOF>""", 126))
        
    def test_empty_class(self):
        """test empty class"""
        self.assertTrue(TestLexer.checkLexeme("""
        class SampleClass {};
        """, """class,SampleClass,{,},;,<EOF>""", 127))

    def test_invalid_symbol(self):
        """test invalid symbol"""
        self.assertTrue(TestLexer.checkLexeme(""" var y = 15 # 25; """, """var,y,=,15,ErrorToken #""", 128))

    def test_escape_sequence_handling(self):
        """test valid escape sequences in string"""
        self.assertTrue(TestLexer.checkLexeme(""" "Text\\nNewline\\tTab\\rReturn\\\\" """, """\"Text\\nNewline\\tTab\\rReturn\\\\",<EOF>""", 129))
        
    def test_nested_loop(self):
        """test nested loops"""
        self.assertTrue(TestLexer.checkLexeme("""
        for a < 10 {
            for b := 0; b < 5; b+=1 {
                continue;
            }
        };
        """, """for,a,<,10,{,for,b,:=,0,;,b,<,5,;,b,+=,1,{,continue,;,},;,},;,<EOF>""", 130))

    def test_function_with_no_body(self):
        """test function with no body"""
        self.assertTrue(TestLexer.checkLexeme("""
        function doNothing();
        """, """function,doNothing,(,),;,<EOF>""", 131))
        
    def test_mixed_operators(self):
        """test mixed operators"""
        self.assertTrue(TestLexer.checkLexeme("""
        y = m - n / o * p % q;
        """, """y,=,m,-,n,/,o,*,p,%,q,;,<EOF>""", 132))
        
    def test_expression_with_parentheses(self):
        """test expression with parentheses"""
        self.assertTrue(TestLexer.checkLexeme("""
        result = (x - y) / (z + w) * (u % v);
        """, """result,=,(,x,-,y,),/,(,z,+,w,),*,(,u,%,v,),;,<EOF>""", 133))

    def test_class_with_method(self):
        """test class with method"""
        self.assertTrue(TestLexer.checkLexeme("""
        class User {
            username string;
            age int;
        }
        function (u User) GetUsername() string {
            return u.username;
        };
        """, """class,User,{,username,string,;,age,int,;,},;,function,(,u,User,),GetUsername,(,),string,{,return,u,.,username,;,},;,<EOF>""", 134))

    def test_malformed_number(self):
        """test malformed number"""
        self.assertTrue(TestLexer.checkLexeme(""" 0897 """, """0,897,<EOF>""", 135))

    def test_logic_operators(self):
        """test logic operators"""
        self.assertTrue(TestLexer.checkLexeme("""
        if (x && y || !z) {};
        """, """if,(,x,&&,y,||,!,z,),{,},;,<EOF>""", 136))

    def test_func_with_params(self):
        """test function with parameters"""
        self.assertTrue(TestLexer.checkLexeme("""
        func sum(a int, b int) int {
            return a + b;
        };
        """, """func,sum,(,a,int,,,b,int,),int,{,return,a,+,b,;,},;,<EOF>""", 137))

    def test_return_none(self):
        """test return none"""
        self.assertTrue(TestLexer.checkLexeme("""
        func fetchData() interface {
            return none;
        };
        """, """func,fetchData,(,),interface,{,return,none,;,},;,<EOF>""", 138))

    def test_assignment_ops(self):
        """test assignment operators"""
        self.assertTrue(TestLexer.checkLexeme("""
        a = 10; b := 20; c += 30;
        """, """a,=,10,;,b,:=,20,;,c,+=,30,;,<EOF>""", 139))

    def test_loop_while(self):
        """test while loop simulation"""
        self.assertTrue(TestLexer.checkLexeme("""
        for (true) {
            a += 1;
        };
        """, """for,(,true,),{,a,+=,1,;,},;,<EOF>""", 140))
        
    def test_logic_expressions(self):
        """test logic expressions"""
        self.assertTrue(TestLexer.checkLexeme("""
        result = (x && y) || (!z && w);
        """, """result,=,(,x,&&,y,),||,(,!,z,&&,w,),;,<EOF>""", 141))

    def test_decimal_expressions(self):
        """test decimal expressions"""
        self.assertTrue(TestLexer.checkLexeme("""
        pi = 3.1415; value = 2.5e-4;
        """, """pi,=,3.1415,;,value,=,2.5e-4,;,<EOF>""", 142))

    def test_increment_decrement_ops(self):
        """test increment and decrement operators"""
        self.assertTrue(TestLexer.checkLexeme("""
        a += 2; b -= 3;
        """, """a,+=,2,;,b,-=,3,;,<EOF>""", 143))

    def test_ternary_like_expr(self):
        """test ternary-like expression"""
        self.assertTrue(TestLexer.checkLexeme("""
        result = x > 5 ? "Big" : "Small";
        """, """result,=,x,>,5,ErrorToken ?""", 144))

    def test_invalid_chars(self):
        """test invalid character"""
        self.assertTrue(TestLexer.checkLexeme("""
        var a = 100 @;
        """, """var,a,=,100,ErrorToken @""", 145))

    def test_hex_octal_nums(self):
        """test hex and octal numbers"""
        self.assertTrue(TestLexer.checkLexeme("""
        hexVal = 0xA1B; octVal = 0o55;
        """, """hexVal,=,0xA1B,;,octVal,=,0o55,;,<EOF>""", 146))

    def test_mul_cmt(self):
        """test mul cmt"""
        self.assertTrue(TestLexer.checkLexeme("""
        "This is an 
        example of multiline comment"
        """, """Unclosed string: "This is an 
""", 147))

    def test_returning_object(self):
        """test returning object"""
        self.assertTrue(TestLexer.checkLexeme("""
        func createCar() Car {
            return Car{"Toyota", 2023};
        };
        """, """func,createCar,(,),Car,{,return,Car,{,"Toyota",,,2023,},;,},;,<EOF>""", 148))

    def test_method_invocation(self):
        """test method invocation"""
        self.assertTrue(TestLexer.checkLexeme("""
        car.startEngine();
        """, """car,.,startEngine,(,),;,<EOF>""", 149))

    def test_variable_declaration(self):
        """test variable declaration with operations"""
        self.assertTrue(TestLexer.checkLexeme("""
        speed = (velocity + acceleration) / time;
        """, """speed,=,(,velocity,+,acceleration,),/,time,;,<EOF>""", 150))

    def test_class_with_list_field(self):
        """test class containing a list field"""
        self.assertTrue(TestLexer.checkLexeme("""
        class Library {
            books [100]Book;
        };
        """, """class,Library,{,books,[,100,],Book,;,},;,<EOF>""", 151))

    def test_skip_condition(self):
        """test skip condition in loop"""
        self.assertTrue(TestLexer.checkLexeme("""
        for count < 20 {
            if (count % 3 == 0) skip;
            display(count);
        };
        """, """for,count,<,20,{,if,(,count,%,3,==,0,),skip,;,display,(,count,),;,},;,<EOF>""", 152))

    def test_list_initialization(self):
        """test list initialization using expressions"""
        self.assertTrue(TestLexer.checkLexeme("""
        values = [3]{10/2, 8-3, 7+4};
        """, """values,=,[,3,],{,10,/,2,,,8,-,3,,,7,+,4,},;,<EOF>""", 153))

    def test_logical_conditions(self):
        """test logical conditions"""
        self.assertTrue(TestLexer.checkLexeme("""
        isValid = (age >= 18) && (!isBanned);
        """, """isValid,=,(,age,>=,18,),&&,(,!,isBanned,),;,<EOF>""", 154))

    def test_large_number(self):
        """test large number"""
        self.assertTrue(TestLexer.checkLexeme("""
        population = 783214567890123456;
        """, """population,=,783214567890123456,;,<EOF>""", 155))

    def test_invalid_decimal_format(self):
        """test invalid decimal format"""
        self.assertTrue(TestLexer.checkLexeme("""
        invalidNum = 4.5.6;
        """, """invalidNum,=,4.5,.,6,;,<EOF>""", 156))

    def test_returning_list(self):
        """test function returning list"""
        self.assertTrue(TestLexer.checkLexeme("""
        func getColors() [3]string {
            return [3]{"red", "blue", "green"};
        };
        """, """func,getColors,(,),[,3,],string,{,return,[,3,],{,"red",,,"blue",,,"green",},;,},;,<EOF>""", 157))

    def test_exit_condition(self):
        """test exit condition in loop"""
        self.assertTrue(TestLexer.checkLexeme("""
        while counter < 100 {
            if (counter == 50) exit;
        };
        """, """while,counter,<,100,{,if,(,counter,==,50,),exit,;,},;,<EOF>""", 158))

    def test_nested_array(self):
        """test nested array structure"""
        self.assertTrue(TestLexer.checkLexeme("""
        var board [3][3]char = {{"X","O","X"}, {"O","X","O"}, {"X","O","X"}};
        """, """var,board,[,3,],[,3,],char,=,{,{,"X",,,"O",,,"X",},,,{,"O",,,"X",,,"O",},,,{,"X",,,"O",,,"X",},},;,<EOF>""", 159))

    def test_hexadecimal_value(self):
        """test hexadecimal value"""
        self.assertTrue(TestLexer.checkLexeme("""
        var colorCode = 0xFF5733;
        """, """var,colorCode,=,0xFF5733,;,<EOF>""", 160))

        
    def test_single_digit_number(self):
        """test single digit number"""
        self.assertTrue(TestLexer.checkLexeme("""
        var num int = 7;
        """, """var,num,int,=,7,;,<EOF>""", 161))

    def test_empty_character(self):
        """test empty character"""
        self.assertTrue(TestLexer.checkLexeme("""
        var emptyChar string = "";
        """, """var,emptyChar,string,=,"",;,<EOF>""", 162))

    def test_unclosed_string(self):
        """test unclosed string"""
        self.assertTrue(TestLexer.checkLexeme("""
        var text string = "Hello
        """, """var,text,string,=,Unclosed string: "Hello
""", 163))

    def test_nested_class(self):
        """test nested class"""
        self.assertTrue(TestLexer.checkLexeme("""
        class Car {
            Engine engine;
            Wheels wheels;
        };
        """, """class,Car,{,Engine,engine,;,Wheels,wheels,;,},;,<EOF>""", 164))

    def test_list_of_objects(self):
        """test list of objects"""
        self.assertTrue(TestLexer.checkLexeme("""
        var students [30]Person;
        """, """var,students,[,30,],Person,;,<EOF>""", 165))

    def test_mixed_arithmetic_operations(self):
        """test mixed arithmetic operations"""
        self.assertTrue(TestLexer.checkLexeme("""
        total = x / (y - z) + a * b;
        """, """total,=,x,/,(,y,-,z,),+,a,*,b,;,<EOF>""", 166))

    def test_boolean_comparisons(self):
        """test boolean comparisons"""
        self.assertTrue(TestLexer.checkLexeme("""
        var isActive = false; var isComplete = true;
        """, """var,isActive,=,false,;,var,isComplete,=,true,;,<EOF>""", 167))

    def test_return_in_method(self):
        """test return inside method"""
        self.assertTrue(TestLexer.checkLexeme("""
        func isEven(n int) bool {
            return n % 2 == 0;
        };
        """, """func,isEven,(,n,int,),bool,{,return,n,%,2,==,0,;,},;,<EOF>""", 168))

    def test_for_each_loop(self):
        """test for-each loop"""
        self.assertTrue(TestLexer.checkLexeme("""
        for item in collection {
            display(item);
        };
        """, """for,item,in,collection,{,display,(,item,),;,},;,<EOF>""", 169))

    def test_large_float(self):
        """test large floating point number"""
        self.assertTrue(TestLexer.checkLexeme("""
        var bigFloat float = 1234567890.123;
        """, """var,bigFloat,float,=,1234567890.123,;,<EOF>""", 170))

    def test_class_with_method(self):
        """test class with method"""
        self.assertTrue(TestLexer.checkLexeme("""
        class Square {
            side float;
        }
        func (s Square) Area() float {
            return s.side * s.side;
        };
        """, """class,Square,{,side,float,;,},;,func,(,s,Square,),Area,(,),float,{,return,s,.,side,*,s,.,side,;,},;,<EOF>""", 171))

    def test_invalid_double_dot(self):
        """test invalid double dot"""
        self.assertTrue(TestLexer.checkLexeme("""
        var y = 45..78;
        """, """var,y,=,45.,.,78,;,<EOF>""", 172))

    def test_multiple_variable_declaration(self):
        """test multiple variable declaration"""
        self.assertTrue(TestLexer.checkLexeme("""
        var a, b, c float = 3.1, 4.2, 5.3;
        """, """var,a,,,b,,,c,float,=,3.1,,,4.2,,,5.3,;,<EOF>""", 173))

    def test_math_library_functions(self):
        """test calling math library functions"""
        self.assertTrue(TestLexer.checkLexeme("""
        res = math.pow(4, 2);
        """, """res,=,math,.,pow,(,4,,,2,),;,<EOF>""", 174))

    def test_invalid_special_character(self):
        """test invalid special character in variable"""
        self.assertTrue(TestLexer.checkLexeme("""
        var a# = 20;
        """, """var,a,ErrorToken #""", 175))

    def test_simple_function(self):
        """test simple function declaration"""
        self.assertTrue(TestLexer.checkLexeme("""
        func greet() {
            print("Hi");
        };
        """, """func,greet,(,),{,print,(,"Hi",),;,},;,<EOF>""", 176))

    def test_logical_operators(self):
        """test logical AND OR NOT operators"""
        self.assertTrue(TestLexer.checkLexeme("""
        var condition = !false && true || false;
        """, """var,condition,=,!,false,&&,true,||,false,;,<EOF>""", 177))

    def test_zero_value(self):
        """test zero value assignment"""
        self.assertTrue(TestLexer.checkLexeme("""
        var zero = 0;
        """, """var,zero,=,0,;,<EOF>""", 178))

    def test_function_returning_default(self):
        """test function returning default value"""
        self.assertTrue(TestLexer.checkLexeme("""
        func defaultVal() int {
            return 0;
        };
        """, """func,defaultVal,(,),int,{,return,0,;,},;,<EOF>""", 179))

    def test_initialize_empty_list(self):
        """test initializing an empty list"""
        self.assertTrue(TestLexer.checkLexeme("""
        var numbers [3]int = {};
        """, """var,numbers,[,3,],int,=,{,},;,<EOF>""", 180))

    def check_string_with_escaped_chars(self):
        """check string containing escape characters"""
        self.assertTrue(TestLexer.checkLexeme("""
        "Welcome\\nNewLine\\tTab"
        """, """\"Welcome\\nNewLine\\tTab\",;,<EOF>""", 181))

    def check_large_hex_value(self):
        """check large hexadecimal number"""
        self.assertTrue(TestLexer.checkLexeme("""
        let hexNumber = 0x1FA2B3;
        """, """let,hexNumber,=,0x1FA2B3,;,<EOF>""", 182))

    def check_valid_unicode_seq(self):
        """check valid unicode sequence"""
        self.assertTrue(TestLexer.checkLexeme("""
        "Symbol: \\u4321"
        """, """Illegal escape in string: "Symbol: \\u""", 183))

    def check_hex_escape_chars(self):
        """check hexadecimal escape sequences"""
        self.assertTrue(TestLexer.checkLexeme("""
        "Hex format: \\x2F"
        """, """Illegal escape in string: "Hex format: \\x""", 184))

    def check_nested_func_calls(self):
        """check nested function invocation"""
        self.assertTrue(TestLexer.checkLexeme("""
        function start() {
            display(calc(5, multiply(6, 7)));
        };
        """, """function,start,(,),{,display,(,calc,(,5,,,multiply,(,6,,,7,),),),;,},;,<EOF>""", 185))

    def check_empty_function_body(self):
        """check empty function body"""
        self.assertTrue(TestLexer.checkLexeme("""
        function noop() {};
        """, """function,noop,(,),{,},;,<EOF>""", 186))

    def check_multiple_return_values(self):
        """check function returning multiple values"""
        self.assertTrue(TestLexer.checkLexeme("""
        function getLocation() (float, float) {
            return 15.2, 42.7;
        };
        """, """function,getLocation,(,),(,float,,,float,),{,return,15.2,,,42.7,;,},;,<EOF>""", 187))

    def check_invalid_var_name(self):
        """check invalid variable name"""
        self.assertTrue(TestLexer.checkLexeme("""
        let #invalid = 10;
        """, """let,ErrorToken #""", 188))

    def check_negative_value(self):
        """check assignment with negative value"""
        self.assertTrue(TestLexer.checkLexeme("""
        let y = -25;
        """, """let,y,=,-,25,;,<EOF>""", 189))

    def check_array_indexing(self):
        """check accessing array elements"""
        self.assertTrue(TestLexer.checkLexeme("""
        z = matrix[8];
        """, """z,=,matrix,[,8,],;,<EOF>""", 190))

    def check_object_initialization(self):
        """check object initialization syntax"""
        self.assertTrue(TestLexer.checkLexeme("""
        let coord Point = {30, 50};
        """, """let,coord,Point,=,{,30,,,50,},;,<EOF>""", 191))

    def check_mixed_escape_seq(self):
        """check string with different escape sequences"""
        self.assertTrue(TestLexer.checkLexeme("""
        "Text\\nNewLine\\tTab\\rReturn"
        """, """\"Text\\nNewLine\\tTab\\rReturn\",;,<EOF>""", 192))

    def check_boolean_expr_assignment(self):
        """check assignment with boolean expressions"""
        self.assertTrue(TestLexer.checkLexeme("""
        let status = (a <= 10) && (b != 7);
        """, """let,status,=,(,a,<=,10,),&&,(,b,!=,7,),;,<EOF>""", 193))

    def check_escaped_double_quotes(self):
        """check escaped double quotes inside string"""
        self.assertTrue(TestLexer.checkLexeme("""
        "He said: \\"Hi!\\""
        """, """\"He said: \\\"Hi!\\\"\",;,<EOF>""", 194))

    def check_hex_addition(self):
        """check hexadecimal number addition"""
        self.assertTrue(TestLexer.checkLexeme("""
        let total = 0x1E + 0x2D;
        """, """let,total,=,0x1E,+,0x2D,;,<EOF>""", 195))

    def check_invalid_escape_char(self):
        """check invalid escape sequence in string"""
        self.assertTrue(TestLexer.checkLexeme("""
        "Unknown \\z escape"
        """, """Illegal escape in string: \"Unknown \\z""", 196))

    def check_func_call_with_arith_expr(self):
        """check function call with arithmetic operations"""
        self.assertTrue(TestLexer.checkLexeme("""
        output = compute(7, 2 + 9);
        """, """output,=,compute,(,7,,,2,+,9,),;,<EOF>""", 197))

    def check_logical_boolean_ops(self):
        """check logical boolean operators"""
        self.assertTrue(TestLexer.checkLexeme("""
        let condition = false || true && !false;
        """, """let,condition,=,false,||,true,&&,!,false,;,<EOF>""", 198))

    def check_incomplete_float(self):
        """check float number without fractional part"""
        self.assertTrue(TestLexer.checkLexeme("""
        let pi = 3.;
        """, """let,pi,=,3.,;,<EOF>""", 199))

    def check_array_func_call_init(self):
        """check array initialized with function calls"""
        self.assertTrue(TestLexer.checkLexeme("""
        let data [4]float = {fetch(), fetch(), fetch(), fetch()};
        """, """let,data,[,4,],float,=,{,fetch,(,),,,fetch,(,),,,fetch,(,),,,fetch,(,),},;,<EOF>""", 99))

    def check_func_returning_array(self):
        """check function returning an array"""
        self.assertTrue(TestLexer.checkLexeme("""
        function getList() [6]string {
            return [6]{"apple", "banana", "cherry", "date", "elderberry", "fig"};
        };
        """, """function,getList,(,),[,6,],string,{,return,[,6,],{,\"apple\",,,\"banana\",,,\"cherry\",,,\"date\",,,\"elderberry\",,,\"fig\",},;,},;,<EOF>""", 100))
