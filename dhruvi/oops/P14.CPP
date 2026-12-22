#include<iostream.h>
#include<conio.h>
void main()
{
	int n,r,sum=0;
	clrscr();

	cout<<"N : ";
	cin>>n;

	while(n!=0)
	{
		r=n%10;
		sum=sum+r;
		n=n/10;
	}

	cout<<"Sum of digits : "<<sum;

getch();
}