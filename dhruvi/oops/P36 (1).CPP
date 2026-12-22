#include<iostream.h>
#include<conio.h>

int n,i;

void prime()
{
	if(i==1)
	{
		cout<<"Prime Number";
		return;
	}

	if(n%i==0)
	{
		cout<<"Not Prime Number";
		return;
	}

	i--;
	prime();
}

void main()
{
	clrscr();

	cout<<"Enter Number: ";
	cin>>n;

	if(n<=1)
		cout<<"Not Prime Number";
	else
	{
		i=n-1;
		prime();
	}

getch();
}