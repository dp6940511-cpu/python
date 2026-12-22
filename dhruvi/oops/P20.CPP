#include<iostream.h>
#include<conio.h>
void main()
{
	int n,a,c=1,i;
	clrscr();

	cout<<"Enter n : ";
	cin>>n;

	cout<<"Enter a : ";
	cin>>a;

	for(i=1;i<=n;i++)
	{
		c*=a;
	}

	cout<<"\nCompute the power of number : "<<c;

getch();
}