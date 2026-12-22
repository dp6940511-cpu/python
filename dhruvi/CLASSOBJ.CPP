#include<iostream.h>
#include<conio.h>
class first
{
	public:
	int a,b,c;
	void get()
	{
		cout<<"A : ";
		cin>>a;
		cout<<"\nB : ";
		cin>>b;
	}
	void sum()
	{
		c=a+b;
	}
	void disp()
	{
		cout<<"\nA : "<<a<<"\nB : "<<b<<"\nSUM : "<<c;
	}
};

void main()
{
	clrscr();

	first f;

	f.get();
	f.sum();
	f.disp();

getch();
}