import markdown #library used to handle markdown text on html
import sympy as sp
from sympy import sqrt
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")

import io #provides the core tools for working with input/output (I/O) streams
import base64 #encode binary data (like images, audio, or encrypted files) into printable ASCII characters

class Punto:
    def __init__(self,x:float,y:float):
        self.x=float(x)
        self.y=float(y)
    
    def __str__(self):
        return f"(x,y)=({self.x},{self.y})"

    def __eq__(self, value):
        return self.x==value.x and self.y==value.y

    def distancia(self,other):
        x_1, y_1, x_2, y_2 = sp.symbols("x_1 y_1 x_2 y_2")
        formula=sqrt((x_2-x_1)**2+(y_2-y_1)**2)
        formatted=sp.sympify(formula)
        substitutions = {
            x_1: sp.UnevaluatedExpr(self.x), #UnevaluatedExpr to avoid evaluating before hand
            y_1: sp.UnevaluatedExpr(self.y),
            x_2: sp.UnevaluatedExpr(other.x),
            y_2: sp.UnevaluatedExpr(other.y)
        }
        formula_evaluated=formatted.subs(substitutions,evaluate=False) #substite list of variables with its values
        result=f"""Given 2 points which coordinates are $(x_1,y_1)$ and $(x_2,y_2)$.The formula to Calculate the distance between them is given by the following equation involving the coordinates mentioned above:$${sp.latex(formatted)}$$ Now given the values $({self.x},{self.y})$ and $({other.x},{other.y})$ the subsitution is the following: $${sp.latex(formula_evaluated)}$$ Then Solving the operation the distance between those two points i equal to $${formula_evaluated.doit()}$$"""#method .doit() to finally solve the expresion
        
        
        '''return markdown.markdown(result, extensions=['mdx_math'], extension_configs={
            'mdx_math': {
                'enable_dollar_delimiter': True
            }
        })'''
        #extension to support latex expressions pip install python-markdown-math

        return result.replace("\n", "<br>")
        
        
    def graph(self):
        plt.scatter(self.x,self.y)
        plt.text(self.x, self.y, f' P1({self.x}, {self.y})', verticalalignment='bottom')
        plt.title("Graph Point")
        plt.xlabel("X Axis")
        plt.ylabel("Y Axis")
        plt.grid(True)
        plt.legend()
        #plt.show()

        buf = io.BytesIO()
        plt.savefig(buf, format="png")
        plt.close()

        buf.seek(0)
        img_base64 = base64.b64encode(buf.read()).decode("utf-8")
        return img_base64

    def graph_distance(self,other):
        x_coords = [self.x, other.x]
        y_coords = [self.y, other.y]
        plt.plot(x_coords, y_coords, marker='o', linestyle='--', color='blue', label='Distance Path')
        plt.text(self.x, self.y, f' P1({self.x}, {self.y})', verticalalignment='bottom')
        plt.text(other.x, other.y, f' P2({other.x}, {other.y})', verticalalignment='bottom')
        plt.title("Distance between P1 and P2")
        plt.xlabel("X Axis")
        plt.ylabel("Y Axis")
        plt.grid(True)
        plt.legend()
        buf = io.BytesIO() #creates an in-memory file, store the image data in your computer's RAM temporarily"
        plt.savefig(buf, format="png") #save the chart into that memory buffer
        plt.close()

        buf.seek(0) #moves the cursor back to the very beginning so you can start reading the data from the start.
        img_base64 = base64.b64encode(buf.read()).decode("utf-8")
        #buf.read(): Reads the raw binary image data from memory.
        #base64.b64encode(...): Converts those raw bytes into a Base64 encoded string.
        #.decode("utf-8"): Converts the resulting Base64 bytes into a standard Python string so it's easy to handle (e.g., to put in a JSON object or HTML tag).
        return img_base64

"""
p1=Punto(-4,-3)
p2=Punto(2,5)

print(p1.distancia(p2))
p1.graph()
p2.graph()
p1.graph_distance(p2)"""