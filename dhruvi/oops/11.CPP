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
		sum=sum*10+r;
		n=n/10;
	}

	cout<<"\nReverse number : "<<sum;

getch();
}