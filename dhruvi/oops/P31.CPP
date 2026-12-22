#include<iostream.h>
#include<conio.h>
long fact(int n)
{
	if(n==0 || n==1)
	{
		return 1;
	}
	else
	{
		return n * fact(n-1);
	}
}

void main()
{
	int n;
	long f;

	clrscr();

	cout<<"Enter a number: ";
	cin>>n;

	f = fact(n);

	cout<<"Factorial = "<<f;

getch();
}