#include<iostream.h>
#include<conio.h>
void main()
{
	int n,t=0,sum=0,r;
	clrscr();

	cout<<"Enetr n : ";
	cin>>n;

	t=n;

	while(n!=0)
	{
		r=n%10;
		sum=sum+(r*r*r);
		n=n/10;
	}

	if(t==sum)
	{
		cout<<"Armstrong number";
	}
	else
	{
		cout<<"Not armstrong number";
	}

getch();
}