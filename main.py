from manim import *
import numpy as np

BG='#080B12'; CY='#38BDF8'; G='#22C55E'; R='#EF4444'; Y='#FACC15'; MUT='#94A3B8'
I=np.eye(2); A=np.array([[2,-1],[1,1]]); S=np.array([[1,0.8],[0,1]]); Q=np.array([[0,-1],[1,0]])

class LinearTransformations(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.title=None
        self.grid=self.plane()
        self.origin=Dot(radius=.065,color=WHITE).set_z_index(5)
        opening=VGroup(Text('LINEAR TRANSFORMATIONS',font_size=52,color=CY),Text('Understanding the geometry behind matrices',font_size=30),Text('Linear Algebra and Calculus (M3)',font_size=26,color=MUT),Text('Hartejsingh Sandhu  |  E25B070723',font_size=30)).arrange(DOWN,buff=.45)
        self.add(opening)
        self.wait(4)
        self.play(FadeOut(opening),run_time=1)
        self.add(self.origin)
        axes=VGroup(Text('x',font_size=22,color=CY).move_to([6.6,.25,0]),Text('y',font_size=22,color=CY).move_to([.25,3.35,0]),Text('0',font_size=18).move_to([-.2,-.2,0])).set_z_index(8)
        self.add(axes)
        self.section(1,'What is a transformation?')
        self.play(Create(self.grid),run_time=5)
        self.move_grid(np.diag([1.5,1]),4)
        self.move_grid(np.diag([1,1.5]),3)
        self.move_grid(S,4)
        self.move_grid(Q,3)
        self.move_grid(I,4)
        p=Dot(self.pt(-3,1),color=CY).set_z_index(6)
        self.play(FadeIn(p),run_time=1)
        self.finish(30)

        self.section(2,'Functions → transformations')
        lens=Ellipse(width=.65,height=2.2,color=CY,fill_opacity=.15).set_z_index(3)
        label=self.caption('Goal: explain how matrices move vectors and scale area')
        self.play(FadeIn(lens),FadeIn(label),run_time=3)
        self.play(p.animate.move_to(self.pt(-2.2,1)),run_time=5)
        self.play(FadeOut(lens),p.animate.move_to(self.pt(-3,1)),run_time=3)
        v=self.arrow((-3,1),Y)
        self.play(GrowArrow(v),run_time=3)
        self.play(Transform(v,self.arrow((-2.2,1),Y)),p.animate.move_to(self.pt(-2.2,1)),run_time=3)
        pts=VGroup(*[Dot(self.pt(x,y),radius=.025,color=CY) for x in range(-6,7) for y in range(-3,4)])
        self.play(FadeOut(v),FadeOut(p),FadeIn(pts),run_time=3)
        self.play(Transform(self.grid,self.plane(S)),pts.animate.apply_matrix(S),run_time=6)
        self.play(FadeOut(pts),FadeOut(label),run_time=2)
        self.finish(60)

        self.section(3,'The rules of linearity')
        left=self.plane().scale(.43).shift(LEFT*3.5); right=self.plane().scale(.43).shift(RIGHT*3.5)
        self.play(FadeOut(self.grid),FadeOut(self.origin),FadeOut(axes),FadeIn(left),FadeIn(right),run_time=3)
        ltext=Text('Nonlinear',font_size=30,color=R).move_to([-3.5,2.5,0]); rtext=Text('Linear',font_size=30,color=G).move_to([3.5,2.5,0])
        self.play(FadeIn(ltext),FadeIn(rtext),run_time=2)
        def warp(p):
            x,y,z=p-LEFT*3.5
            a=.45*(x*x+y*y)
            return LEFT*3.5+np.array([x*np.cos(a)-y*np.sin(a),x*np.sin(a)+y*np.cos(a),z])
        curved=left.copy()
        for line in curved: line.insert_n_curves(25)
        curved.apply_function(warp)
        self.play(Transform(left,curved),Transform(right,self.plane(S).scale(.43).shift(RIGHT*3.5)),run_time=6)
        marks=VGroup(Text('×',color=R,font_size=60).move_to([-3.5,-2.4,0]),Text('✓',color=G,font_size=60).move_to([3.5,-2.4,0]))
        rule=self.caption('Straight, evenly spaced grid lines • Fixed origin')
        pin=Dot(RIGHT*3.5,color=WHITE).set_z_index(6)
        self.play(FadeIn(marks),FadeIn(rule),FadeIn(pin),run_time=3)
        self.wait(2)
        formal=VGroup(Text('T: R² → R²   |   u, v: vectors; c: scalar',font_size=25),Text('T(u + v) = T(u) + T(v)',font_size=30,color=G),Text('T(cu) = cT(u)   ⇒   T(0) = 0',font_size=30,color=G)).arrange(DOWN,buff=.18).move_to([0,-2.5,0])
        panel=VGroup(BackgroundRectangle(formal,color=BG,fill_opacity=1,buff=.2),formal).set_z_index(20)
        self.play(FadeOut(rule),FadeIn(panel),run_time=1)
        self.wait(5)
        self.play(FadeOut(panel),run_time=1)
        self.play(*[FadeOut(m) for m in [left,right,ltext,rtext,marks,pin]],run_time=3)
        self.grid=self.plane(); self.play(FadeIn(self.grid),FadeIn(self.origin),FadeIn(axes),run_time=3)
        self.finish(95)

        self.section(4,'Basis vectors')
        i=self.arrow((1,0),G); j=self.arrow((0,1),R); v=self.arrow((2,1),Y)
        il=Text('î',color=G,font_size=34).next_to(i.get_end(),DOWN); jl=Text('ĵ',color=R,font_size=34).next_to(j.get_end(),LEFT)
        self.play(GrowArrow(i),FadeIn(il),run_time=4)
        self.play(GrowArrow(j),FadeIn(jl),run_time=4)
        self.play(GrowArrow(v),run_time=4)
        guides=self.guides(I); self.play(Create(guides),run_time=4)
        formula=self.caption('v = 2î + ĵ',Y); self.play(FadeIn(formula),run_time=3)
        self.wait(7); self.play(FadeOut(il),FadeOut(jl),run_time=2)
        self.finish(125)

        self.section(5,'Follow the basis vectors')
        self.play(Transform(self.grid,self.plane(A)),Transform(i,self.arrow(A[:,0],G)),Transform(j,self.arrow(A[:,1],R)),Transform(v,self.arrow(A@np.array([2,1]),Y)),Transform(guides,self.guides(A)),run_time=10)
        c1=Text('(2, 1)',font_size=26,color=G).next_to(i.get_end(),DOWN); c2=Text('(-1, 1)',font_size=26,color=R).next_to(j.get_end(),LEFT)
        self.play(FadeIn(c1),FadeIn(c2),run_time=3)
        f2=self.caption('T(v) = 2T(î) + T(ĵ)',Y)
        self.play(Transform(formula,f2),run_time=3)
        self.wait(10); self.play(FadeOut(guides),FadeOut(v),FadeOut(formula),run_time=2)
        self.finish(155)

        self.section(6,'Enter the matrix')
        world=VGroup(self.grid,self.origin,i,j,c1,c2)
        self.play(FadeOut(axes),run_time=1)
        self.play(world.animate.scale(.48,about_point=ORIGIN).shift(LEFT*3.2),run_time=4)
        mat=self.matrix(A).move_to(RIGHT*3.1)
        self.play(FadeIn(mat[0]),FadeIn(mat[1]),run_time=3)
        self.play(TransformFromCopy(c1,mat[2]),run_time=4)
        self.play(TransformFromCopy(c2,mat[3]),run_time=4)
        cap=self.caption('Column 1: T(î)     •     Column 2: T(ĵ)')
        self.play(FadeIn(cap),run_time=2); self.wait(2)
        self.play(FadeOut(cap),run_time=1)
        steps=VGroup(*[Text(t,font_size=26,color=Y if k==3 else WHITE) for k,t in enumerate(['v = (2, 1)   →   T(v) = Av','= 2(2, 1) + 1(−1, 1)','= (4 − 1, 2 + 1)','= (3, 3)'])]).arrange(DOWN,aligned_edge=LEFT,buff=.22).move_to([3.1,-1.8,0])
        for step in steps: self.play(FadeIn(step),run_time=2); self.wait(1)
        result=Arrow(self.origin.get_center(),self.origin.get_center()+.48*self.pt(3,3),buff=0,color=Y)
        self.play(GrowArrow(result),run_time=2); self.wait(3)
        self.play(FadeOut(steps),FadeOut(result),run_time=1)
        self.play(FadeOut(world),FadeOut(mat),run_time=2)
        self.grid=self.plane(); self.origin=Dot(radius=.065,color=WHITE).set_z_index(5)
        self.play(FadeIn(self.grid),FadeIn(self.origin),FadeIn(axes),run_time=1)
        self.finish(195)

        self.section(7,'Rotation • Shear • Scaling')
        cap=self.caption('Rotation: 90° counterclockwise')
        self.play(FadeIn(cap),run_time=1); self.play(Rotate(self.grid,angle=PI/2,about_point=ORIGIN),run_time=6); self.wait(2); self.move_grid(I,2)
        self.play(Transform(cap,self.caption('Shear: x → x + 0.8y')),run_time=1); self.move_grid(S,5); self.wait(1); self.move_grid(I,2)
        self.play(Transform(cap,self.caption('Scaling: (x, y) → (1.5x, 1.5y)')),run_time=1); self.move_grid(1.5*I,4); self.move_grid(I,2)
        square=self.area(I); self.play(FadeOut(cap),FadeIn(square),run_time=2)
        self.finish(230)

        self.section(8,'The determinant')
        cap=self.caption('Unit square: area = 1',Y); self.play(FadeIn(cap),run_time=2)
        D=A
        self.play(Transform(self.grid,self.plane(D)),Transform(square,self.area(D)),run_time=7)
        self.play(Transform(cap,self.caption('det(A) = 2(1) − (−1)(1) = 3  •  Area triples',Y)),run_time=3); self.wait(3)
        self.play(Transform(cap,self.caption('|det(A)| = area factor; sign = orientation',Y)),run_time=2)
        C=np.array([[1,1],[0,0]])
        self.play(Transform(self.grid,self.plane(C)),Transform(square,self.area(C)),run_time=6)
        self.play(Transform(cap,self.caption('det(C) = 0  •  Area collapses',Y)),run_time=2); self.wait(2)
        self.play(Transform(self.grid,self.plane(I)),FadeOut(square),FadeOut(cap),run_time=2)
        self.finish(260)

        self.section(9,'Chaining transformations')
        cap=self.caption('Step 1: Rotate (R)'); self.play(FadeIn(cap),run_time=2); self.play(Rotate(self.grid,angle=PI/2,about_point=ORIGIN),run_time=5)
        self.play(Transform(cap,self.caption('Step 2: Shear (S)')),run_time=2); self.move_grid(S@Q,5); self.wait(2)
        self.play(Transform(cap,self.caption('Rewind')),run_time=1); self.move_grid(I,3)
        self.play(Transform(cap,self.caption('Combined transformation: S × R')),run_time=2); self.move_grid(S@Q,5)
        self.play(Transform(cap,self.caption('Read right to left: first R, then S')),run_time=2)
        self.finish(290)

        self.section(10,'Why it matters')
        self.play(FadeOut(self.grid),FadeOut(self.origin),FadeOut(cap),FadeOut(axes),run_time=2)
        cube=self.wirecube(0); label=self.caption('Computer graphics • 3D rotation')
        self.play(Create(cube),FadeIn(label),run_time=3)
        self.play(UpdateFromAlphaFunc(cube,lambda m,a:m.become(self.wirecube(a*TAU))),run_time=5)
        arm=VGroup(Line(LEFT*2,ORIGIN,color=CY,stroke_width=8),Line(ORIGIN,RIGHT*1.8+UP,color=G,stroke_width=8),Dot(LEFT*2,color=WHITE),Dot(ORIGIN,color=WHITE),Dot(RIGHT*1.8+UP,color=Y))
        self.play(FadeOut(cube),FadeIn(arm),Transform(label,self.caption('Robotics • Coordinate transformations')),run_time=2)
        self.play(Rotate(arm,angle=PI/3,about_point=LEFT*2),run_time=3)
        layers=[VGroup(*[Dot([x,y,0],radius=.10,color=CY) for y in np.linspace(-1.7,1.7,n)]) for x,n in [(-3,4),(0,5),(3,3)]]
        edges=VGroup(*[Line(a.get_center(),b.get_center(),color=CY,stroke_opacity=.3,stroke_width=1.5) for L,H in zip(layers,layers[1:]) for a in L for b in H])
        net=VGroup(edges,*layers)
        self.play(FadeOut(arm),FadeIn(net),Transform(label,self.caption('Artificial intelligence • Linear layers')),run_time=2)
        for layer in layers: self.play(layer.animate.set_color(Y),run_time=1)
        self.play(FadeOut(net),FadeOut(label),FadeOut(self.title),run_time=2)
        summary=VGroup(Text('THREE KEY TAKEAWAYS',font_size=43,color=CY),Text('1. Linearity preserves addition and scalar multiplication.',font_size=29),Text('2. Matrix columns tell us where basis vectors land.',font_size=29),Text('3. The absolute determinant gives the area scale.',font_size=29)).arrange(DOWN,buff=.4)
        self.play(FadeIn(summary),run_time=1)
        self.wait(8)
        self.play(FadeOut(summary),run_time=1)

        credits=VGroup(Text('SUMMARY & CREDITS',font_size=42,color=CY),Text('Hartejsingh Sandhu  |  E25B070723',font_size=28),Text('Animation: Python + Manim Community',font_size=26),Text('Narration: student voiceover',font_size=26),Text('AI assistance: Gemini — scripting and animation code',font_size=25),Text('Reference: M3 Animation Video Project Instructions',font_size=24),Text('Visual inspiration: 3Blue1Brown, Essence of Linear Algebra',font_size=23),Text('Music: none',font_size=23,color=MUT)).arrange(DOWN,buff=.25)
        self.play(FadeIn(credits),run_time=1)
        self.wait(9)

    def pt(self,x,y): return np.array([.65*x,.65*y,0.])
    def plane(self,M=I):
        lines=VGroup()
        for k in range(-12,13):
            for a,b in [((k,-8),(k,8)),((-12,k),(12,k))]:
                if abs(k)>8 and a[1]==b[1]: continue
                p=M@np.array(a); q=M@np.array(b)
                lines.add(Line(self.pt(*p),self.pt(*q) if np.linalg.norm(p-q)>1e-8 else self.pt(*q)+RIGHT*1e-6,color=CY,stroke_width=2 if k==0 else 1,stroke_opacity=.8 if k==0 else .36))
        return lines.set_z_index(-2)
    def move_grid(self,M,t): self.play(Transform(self.grid,self.plane(M)),run_time=t)
    def arrow(self,xy,c): return Arrow(ORIGIN,self.pt(*xy),buff=0,color=c,stroke_width=5,max_tip_length_to_length_ratio=.22).set_z_index(4)
    def guides(self,M):
        p=self.pt(*(M@np.array([2,0]))); q=self.pt(*(M@np.array([2,1])))
        return VGroup(DashedLine(ORIGIN,p,color=G),DashedLine(p,q,color=R))
    def area(self,M):
        pts=[self.pt(*(M@np.array(p))) for p in [(0,0),(1,0),(1,1),(0,1)]]
        return Polygon(*pts,color=Y,fill_color=Y,fill_opacity=.45,stroke_width=3).set_z_index(2)
    def caption(self,s,c=WHITE):
        t=Text(s,font_size=28,color=c).to_edge(DOWN,buff=.32)
        bg=BackgroundRectangle(t,color=BG,fill_opacity=.96,buff=.15)
        return VGroup(bg,t).set_z_index(10)
    def section(self,n,s):
        t=Text(f'{n:02d} / 10   •   {s}',font_size=30,color=WHITE).to_edge(UP,buff=.25)
        bg=BackgroundRectangle(t,color=BG,fill_opacity=.96,buff=.15)
        new=VGroup(bg,t).set_z_index(10)
        if self.title is None: self.play(FadeIn(new),run_time=1); self.title=new
        else: self.play(Transform(self.title,new),run_time=1)
    def finish(self,target):
        remaining=target-self.time
        if remaining>0.05: self.wait(remaining)
    def matrix(self,M):
        l=Text('[',font_size=100,color=WHITE).move_to(LEFT*1.1); r=Text(']',font_size=100,color=WHITE).move_to(RIGHT*1.1)
        cols=[]
        for k,c in enumerate([G,R]):
            col=VGroup(*[Text(str(M[j,k]),font_size=44,color=c) for j in range(2)]).arrange(DOWN,buff=.35).move_to(RIGHT*(k-.5)*.9)
            cols.append(col)
        return VGroup(l,r,*cols)
    def wirecube(self,a):
        vertices=np.array([[x,y,z] for x in [-1,1] for y in [-1,1] for z in [-1,1]])
        rot=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
        p=vertices@rot.T
        projected=[np.array([x+.35*z,y+.25*z,0])*1.35 for x,y,z in p]
        return VGroup(*[Line(projected[i],projected[j],color=CY,stroke_width=3) for i in range(8) for j in range(i+1,8) if np.sum(vertices[i]!=vertices[j])==1])
