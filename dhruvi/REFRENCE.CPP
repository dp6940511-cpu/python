#include<iostream.h>
#include<conio.h>
class first
{
	public:
	int a,b,x,y;
	void get()
	{
		cout<<"\nA : ";
		cin>>a;
		cout<<"B : ";
		cin>>b;
	}
	void sum(first f,first f1)
	{
		x=f.a+f1.a;
		y=f.b+f1.b;
	}
	void disp()
	{
		cout<<"\nSum of a : "<<x<<"\nSum of b : "<<y;
	}
};
void main()
{
	clrscr();

	first f,f1;

	f.get();
	f1.get();
	f1.sum(f,f1);
	f1.disp();

getch();
}