#include<iostream.h>
#include<conio.h>
void main()
{
	int n,i,r,sum=0;
	clrscr();

	cout<<"Enter n : ";
	cin>>n;

	while(n!=0)
	{
		r=n%10;
		sum++;
		n=n/10;
	}

	cout<<"\nCount of digit in integer : "<<sum;

getch();
}