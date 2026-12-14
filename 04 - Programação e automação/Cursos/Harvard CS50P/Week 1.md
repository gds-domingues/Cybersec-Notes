---
tipo: curso
notion_id: 1c3b843c69aa8104808bff57651916ff
fonte_url: https://app.notion.com/p/1c3b843c69aa8104808bff57651916ff
titulo_original: Week 1
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Harvard CS50P
- Support Materials
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.316Z'
tags:
- area/programacao-e-automacao
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/linguagens-e-algoritmos
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_04
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Harvard CS50P
modulo: Aulas e materiais
---
# Week 1

[[04 - Programação e automação/Cursos/Harvard CS50P/00 - Curso - Harvard CS50P#Aulas e materiais|Harvard CS50P]]

## [<b>Conditionals</b>](https://cs50.harvard.edu/python/2022/notes/1/#conditionals)

- Conditionals allow you, the programmer, to allow your program to make decisions: As if your program has the choice between taking the left-hand road or the right-hand road based upon certain conditions.
- Built within Python are a set of “operators” that can are used to ask mathematical questions.
- <code>></code> and <code><</code> symbols are probably quite familiar to you.
- <code>>=</code> denotes “greater than or equal to.”
- <code><=</code> denotes “less than or equal to.”
- <code>==</code> denotes “equals, though do notice the double equal sign! A single equal sign would assign a value. Double equal signs are used to compare variables.
- <code>!=</code> denotes “not equal to.
- Conditional statements compare a left-hand term to a right-hand term.

## [<b>if Statements</b>](https://cs50.harvard.edu/python/2022/notes/1/#if-statements)

<ul>
<li>
In your terminal window, type <code>code compare.py</code>. This will create a brand new file called “compare.”
</li>
<li>

In the text editor window, begin with the following:

<code>x </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's x? "))
y </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's y? "))

if x </code><b><code><</code></b><code> y:
    </code><b><code>print</code></b><code>("x is less than y")</code>

Notice how your program takes the input of the user for both x and y, casting them as integers and saving them into their respective x and y variables. Then, the <code>if</code> statement compares x and y. If the condition of <code>x < y</code> is met, the <code>print</code> statement is executed.
</li>
<li>
If statements use <code>bool</code> or boolean values (true or false) to decide whether or not to execute. If the statement of <code>x > y</code> is true, the compiler will register it as <code>true</code> and execute the code.
</li>
</ul>

## [<b>Control Flow, elif, and else</b>](https://cs50.harvard.edu/python/2022/notes/1/#control-flow-elif-and-else)

<ul>
<li>

Further revise your code as follows:

<code>x </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's x? "))
y </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's y? "))

if x </code><b><code><</code></b><code> y:
    </code><b><code>print</code></b><code>("x is less than y")
if x </code><b><code>></code></b><code> y:
    </code><b><code>print</code></b><code>("x is greater than y")
if x </code><b><code>==</code></b><code> y:
    </code><b><code>print</code></b><code>("x is equal to y")</code>

Notice how you are providing a series of <code>if</code> statements. First, the first <code>if</code> statement is evaluated. Then, the second <code>if</code> statement runs its evaluation. Finally, the last <code>if</code> statement runs its evaluation. This flow of decisions is called “control flow.”
</li>
<li>

Our code can be represented as follows:
</li>
<li>

This program can be improved by not asking three consecutive questions. After all, not all three questions can have an outcome of true! Revise your program as follows:

<code>x </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's x? "))
y </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's y? "))

if x </code><b><code><</code></b><code> y:
    </code><b><code>print</code></b><code>("x is less than y")
elif x </code><b><code>></code></b><code> y:
    </code><b><code>print</code></b><code>("x is greater than y")
elif x </code><b><code>==</code></b><code> y:
    </code><b><code>print</code></b><code>("x is equal to y")</code>

Notice how the use of <code>elif</code> allows the program to make less decisions. First, the <code>if</code> statement is evaluated. If this statement is found to be true, all the <code>elif</code> statements not be run at all. However, if the <code>if</code> statement is evaluated and found to be false, the first <code>elif</code> will be evaluated. If this is true, it will not run the final evaluation.
</li>
<li>

Our code can be represented as follows:
</li>
<li>
While your computer may not notice a difference speed-wise between our first program and this revised program, consider how an online server running billions or trillions of these types of calculations each day could definitely be impacted by such a small coding decision.
</li>
<li>

There is one final improvement we can make to our program. Notice how logically <code>elif x == y</code> is not a necessary evaluation to run. After all, if logically x is not less than y AND x is not greater than y, x MUST equal y. Therefore, we don’t have to run <code>elif x == y</code>. We can create a “catch-all,” default outcome using an <code>else</code> statement. We can revise as follows:

<code>x </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's x? "))
y </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's y? "))

if x </code><b><code><</code></b><code> y:
    </code><b><code>print</code></b><code>("x is less than y")
elif x </code><b><code>></code></b><code> y:
    </code><b><code>print</code></b><code>("x is greater than y")
else:
    </code><b><code>print</code></b><code>("x is equal to y")</code>

Notice how the relative complexity of this program has decreased through our revision.
</li>
<li>
Our code can be represented as follows:
</li>
</ul>

## [<b>or</b>](https://cs50.harvard.edu/python/2022/notes/1/#or)

- <code>or</code> allows your program to decide between one or more alternatives. For example, we could further edit our program as follows:
  

  <code>x </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's x? "))
  y </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's y? "))

  if x </code><b><code><</code></b><code> y </code><b><code>or</code></b><code> x </code><b><code>></code></b><code> y:
      </code><b><code>print</code></b><code>("x is not equal to y")
  else:
      </code><b><code>print</code></b><code>("x is equal to y")</code>
  

  

  Notice that the result of our program is the same, but the complexity is decreased and the efficiency of our code is increased.
  

- At this point, our code is pretty great. However, could the design be further improved? We could further edit our code as follows:
  

  <code>x </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's x? "))
  y </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's y? "))

  if x </code><b><code>!=</code></b><code> y:
      </code><b><code>print</code></b><code>("x is not equal to y")
  else:
      </code><b><code>print</code></b><code>("x is equal to y")</code>
  

  

  Notice how we removed the <code>or</code> entirely, and simply asked “is x not equal to y?” We ask one and only one question. Very efficient!
  

- For the purpose of illustration, we could also change our code as follows:
  

  <code>x </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's x? "))
  y </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's y? "))

  if x </code><b><code>==</code></b><code> y:
      </code><b><code>print</code></b><code>("x is equal to y")
  else:
      </code><b><code>print</code></b><code>("x is not equal to y")</code>
  

  

  Notice that the <code>==</code> operator evaluates if what is on the left and right are equal to one another. That use of double equal signs is very important. If you use only one equal sign, an error will likely be thrown by the compiler.
  

- Our code can be illustrated as follows:

## [<b>and</b>](https://cs50.harvard.edu/python/2022/notes/1/#and)

- Similar to <code>or</code>, <code>and</code> can be used within conditional statements.
- Execute in the terminal window <code>code grade.py</code>. Start your new program as follows:
  

  <code>score </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("Score: "))

  if score </code><b><code>>=</code></b><code> 90 </code><b><code>and</code></b><code> score </code><b><code><=</code></b><code> 100:
      </code><b><code>print</code></b><code>("Grade: A")
  elif score </code><b><code>>=</code></b><code>80 </code><b><code>and</code></b><code> score </code><b><code><</code></b><code> 90:
      </code><b><code>print</code></b><code>("Grade: B")
  elif score </code><b><code>>=</code></b><code>70 </code><b><code>and</code></b><code> score </code><b><code><</code></b><code> 80:
      </code><b><code>print</code></b><code>("Grade: C")
  elif score </code><b><code>>=</code></b><code>60 </code><b><code>and</code></b><code> score </code><b><code><</code></b><code> 70:
      </code><b><code>print</code></b><code>("Grade: D")
  else:
      </code><b><code>print</code></b><code>("Grade: F")</code>
  

  

  Notice that executing <code>python grade.py</code> you will be able to input a score and get a grade. However, notice how there are potentials for bugs.
  

- Typically, we do not want to ever trust our user to input the correct information. We could improve our code as follows:
  

  <code>  score </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("Score: "))

    if 90 </code><b><code><=</code></b><code> score </code><b><code><=</code></b><code> 100:
        </code><b><code>print</code></b><code>("Grade: A")
    elif 80 </code><b><code><=</code></b><code> score </code><b><code><</code></b><code> 90:
        </code><b><code>print</code></b><code>("Grade: B")
    elif 70 </code><b><code><=</code></b><code> score </code><b><code><</code></b><code> 80:
        </code><b><code>print</code></b><code>("Grade: C")
    elif 60 </code><b><code><=</code></b><code> score </code><b><code><</code></b><code> 70:
        </code><b><code>print</code></b><code>("Grade: D")
    else:
        </code><b><code>print</code></b><code>("Grade: F")</code>
  

  

  Notice how Python allows you to chain together the operators and conditions in a way quite uncommon to other programming languages.
  

- Still, we can further improve our program:
  

  <code>score </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("Score: "))

  if score </code><b><code>>=</code></b><code> 90:
      </code><b><code>print</code></b><code>("Grade: A")
  elif score </code><b><code>>=</code></b><code> 80:
      </code><b><code>print</code></b><code>("Grade: B")
  elif score </code><b><code>>=</code></b><code> 70:
      </code><b><code>print</code></b><code>("Grade: C")
  elif score </code><b><code>>=</code></b><code> 60:
      </code><b><code>print</code></b><code>("Grade: D")
  else:
      </code><b><code>print</code></b><code>("Grade: F")</code>
  

  

  Notice how the program is improved by asking fewer questions. This makes our program easier to read and far more maintainable in the future.
  

- You can learn more in Python’s documentation on [control flow](https://docs.python.org/3/tutorial/controlflow.html).

## [<b>Modulo</b>](https://cs50.harvard.edu/python/2022/notes/1/#modulo)

- In mathematics, parity refers to whether a number is either even or odd.
- The modulo <code>%</code> operator in programming allows one to see if two numbers divide evenly or divide and have a remainder.
- For example, 4 % 2 would result in zero, because it evenly divides. However, 3 % 2 does not divide evenly and would result in a number other than zero!
- In the terminal window, create a new program by typing <code>code parity.py</code>. In the text editor window, type your code as follows:
  

  <code>x </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's x? "))

  if x </code><b><code>%</code></b><code> 2 </code><b><code>==</code></b><code> 0:
      </code><b><code>print</code></b><code>("Even")
  else:
      </code><b><code>print</code></b><code>("Odd")</code>
  

  

  Notice how our users can type in any number 1 or greater to see if it is even or odd.
  

## [<b>Creating Our Own Parity Function</b>](https://cs50.harvard.edu/python/2022/notes/1/#creating-our-own-parity-function)

- As discussed in Lecture 0, you will find it useful to create a function of your own!
- We can create our own function to check whether a number is even or odd. Adjust your code as follows:
  

  <code>def </code><b><code>main</code></b><code>():
      x </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's x? "))
      if </code><b><code>is_even</code></b><code>(x):
          </code><b><code>print</code></b><code>("Even")
      else:
          </code><b><code>print</code></b><code>("Odd")

  def </code><b><code>is_even</code></b><code>(n):
      if n </code><b><code>%</code></b><code> 2 </code><b><code>==</code></b><code> 0:
          return True
      else:
          return False

  </code><b><code>main</code></b><code>()</code>
  

  

  Notice that one reason our <code>if</code> statement <code>is_even(x)</code> works, even though there is no operator there. This is because our function returns a <code>bool</code> (or boolean), true or false, back to the main function. The <code>if</code> statement simply evaluates whether or not <code>is_even</code> of <code>x</code> is true or false.
  

## [<b>Pythonic</b>](https://cs50.harvard.edu/python/2022/notes/1/#pythonic)

- In the programming world, there are types of programming that are called “Pythonic” in nature. That is, there are ways to program that are sometimes only seen in Python programming. Consider the following revision to our program:
  

  <code>def </code><b><code>main</code></b><code>():
      x </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's x? "))
      if </code><b><code>is_even</code></b><code>(x):
          </code><b><code>print</code></b><code>("Even")
      else:
          </code><b><code>print</code></b><code>("Odd")

  def </code><b><code>is_even</code></b><code>(n):
      return True if n </code><b><code>%</code></b><code> 2 </code><b><code>==</code></b><code> 0 else False

  </code><b><code>main</code></b><code>()</code>
  

  

  Notice that this return statement in our code is almost like a sentence in English. This is a unique way of coding only seen in Python.
  

- We can further revise our code and make it more and more readable:
  

  <code>def </code><b><code>main</code></b><code>():
      x </code><b><code>=</code></b><code> </code><b><code>int</code></b><code>(</code><b><code>input</code></b><code>("What's x? "))
      if </code><b><code>is_even</code></b><code>(x):
          </code><b><code>print</code></b><code>("Even")
      else:
          </code><b><code>print</code></b><code>("Odd")

  def </code><b><code>is_even</code></b><code>(n):
      return n </code><b><code>%</code></b><code> 2 </code><b><code>==</code></b><code> 0

  </code><b><code>main</code></b><code>()</code>
  

  

  Notice that the program will evaluate what is happening within the <code>n % 2 == 0</code> as either true or false and simply return that to the main function.
  

# [<b><code>match</code></b>](https://cs50.harvard.edu/python/2022/notes/1/#match)

- Similar to <code>if</code>, <code>elif</code>, and <code>else</code> statements, <code>match</code> statements can be used to conditionally run code that matches certain values.
- Consider the following program:
  

  <code>  name </code><b><code>=</code></b><code> </code><b><code>input</code></b><code>("What's your name? ")

    if name </code><b><code>==</code></b><code> "Harry":
        </code><b><code>print</code></b><code>("Gryffindor")
    elif name </code><b><code>==</code></b><code> "Hermione":
        </code><b><code>print</code></b><code>("Gryffindor")
    elif name </code><b><code>==</code></b><code> "Ron": 
        </code><b><code>print</code></b><code>("Gryffindor")
    elif name </code><b><code>==</code></b><code> "Draco":
        </code><b><code>print</code></b><code>("Slytherin")
    else:
        </code><b><code>print</code></b><code>("Who?")</code>
  

  

  Notice the first three conditional statements print the same response.
  

- We can improve this code slightly with the use of the <code>or</code> keyword:
  

  <code>  name </code><b><code>=</code></b><code> </code><b><code>input</code></b><code>("What's your name? ")

    if name </code><b><code>==</code></b><code> "Harry" </code><b><code>or</code></b><code> name </code><b><code>==</code></b><code> "Hermione" </code><b><code>or</code></b><code> name </code><b><code>==</code></b><code> "Ron": 
        </code><b><code>print</code></b><code>("Gryffindor")
    elif name </code><b><code>==</code></b><code> "Draco":
        </code><b><code>print</code></b><code>("Slytherin")
    else:
        </code><b><code>print</code></b><code>("Who?")</code>
  

  

  Notice the number of <code>elif</code> statements has decreased, improving the readability of our code.
  

- Alternatively, we can use <code>match</code> statements to map names to houses. Consider the following code:
  

  <code>  name </code><b><code>=</code></b><code> </code><b><code>input</code></b><code>("What's your name? ")

    match name: 
        case "Harry":
            </code><b><code>print</code></b><code>("Gryffindor")
        case "Hermione":
            </code><b><code>print</code></b><code>("Gryffindor")
        case "Ron": 
            </code><b><code>print</code></b><code>("Gryffindor")
        case "Draco":
            </code><b><code>print</code></b><code>("Slytherin")
        case _:
            </code><b><code>print</code></b><code>("Who?")</code>
  

  

  Notice the use of the <code>_</code> symbol in the last case. This will match with any input, resulting in similar behavior as an <code>else</code> statement.
  

- A match statement compares the value following the <code>match</code> keyword with each of the values following the <code>case</code> keywords. In the event a match is found, the respective indented code section is executed and the program stops the matching.
- We can improve the code:
  

  <code>  name </code><b><code>=</code></b><code> </code><b><code>input</code></b><code>("What's your name? ")

    match name: 
        case "Harry" </code><b><code>|</code></b><code> "Hermione" </code><b><code>|</code></b><code> "Ron":
            </code><b><code>print</code></b><code>("Gryffindor")
        case "Draco":
            </code><b><code>print</code></b><code>("Slytherin")
        case _:
            </code><b><code>print</code></b><code>("Who?")</code>
  

  

  Notice, the use of the single vertical bar <code>|</code>. Much like the <code>or</code> keyword, this allows us to check for multiple values in the same <code>case</code> statement.
  

## [<b>Summing Up</b>](https://cs50.harvard.edu/python/2022/notes/1/#summing-up)

You now have the power within Python to use conditional statements to ask questions and have your program take action accordingly. In this lecture, we discussed…

- Conditionals;
- <code>if</code> Statements;
- Control flow, <code>elif</code>, and <code>else</code>;
- <code>or</code>;
- <code>and</code>;
- Modulo;
- Creating your own function;
- Pythonic coding;
- and <code>match</code>.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8104808bff57651916ff)
