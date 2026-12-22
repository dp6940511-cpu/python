#include<iostream.h>
#include<conio.h>
int get(int a,int b)
{
	return a+b;
}

void main()
{
	int a,b;
	clrscr();

	cout<<"Enter a : ";
	cin>>a;
	cout<<"Enter b : ";
	cin>>b;

	cout<<"a+b="<<get(a,b);

getch();
}