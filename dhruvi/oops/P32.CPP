#include<iostream.h>
#include<conio.h>
int fib(int n)
{
	if(n==0)
	{
		return 0;
	}
	else if(n==1)
	{
		return 1;
	}
	else
	{
		return fib(n-1)+fib(n-2);
	}
}

void main()
{
	int n,i;
	clrscr();

	cout<<"Enter number of terms: ";
	cin>>n;

	cout<<"Fibonacci Series:\n";

	for(i=0;i<n;i++)
	{
			cout<<fib(i)<<" ";
	}
getch();
}