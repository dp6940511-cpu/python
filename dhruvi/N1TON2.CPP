#include<iostream.h>
#include<conio.h>
void main()
{
	int n1,n2,sum=0;
	clrscr();

	cout<<"Enter N1 : ";
	cin>>n1;

	cout<<"Enter N2 : ";
	cin>>n2;

	for(;n1<=n2;n1++)
	{
		if(n1%2==0)
		{
			cout<<"\nEven number = "<<n1;
		}
		else
		{
			sum+=n1;
		}
	}

	cout<<"\nSum of odd number : "<<sum;


getch();
}