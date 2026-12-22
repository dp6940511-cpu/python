#include<iostream.h>
#include<conio.h>
class first
{
	public:
	int a,b,c;
	void get();
	void sum()
	{
		c=a+b;
	}
	void disp()
	{
		sum();
		cout<<"A : "<<a<<"\nB : "<<b<<"\nSum : "<<c;
	}
};
inline void first :: get()
{
	cout<<"A : ";
	cin>>a;
	cout<<"\nB : ";
	cin>>b;
}
void main()
{
	clrscr();

	first f;

	f.get();
	f.disp();

getch();
}