#include<iostream.h>
#include<conio.h>
void main()
{
	int a,b,c;
	clrscr();

	cout<<"A : ";
	cin>>a;
	cout<<"\nB : ";
	cin>>b;

	c=a;
	a=b;
	b=c;

	cout<<"\nA : "<<a<<"\nB : "<<b;

getch();
}