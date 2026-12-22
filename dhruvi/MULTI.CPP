#include<iostream.h>
#include<conio.h>
class A
{
	public :
	int a,b;
	void get()
	{
		cout<<"A : ";
		cin>>a;
		cout<<"B : ";
		cin>>b;
	}
};
class B : public A
{
	public :
	int c;
	void sum()
	{
		c=a+b;
	}
};

class C : public B
{
	public:
	void disp()
	{
		cout<<"A : "<<a<<"\nB : "<<b<<"\nSUM : "<<c;
	}
};

void main()
{
	clrscr();

	C t;
	t.get();
	t.sum();
	t.disp();

getch();
}