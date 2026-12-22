#include<iostream.h>
#include<conio.h>
void main()
{
	int a[20],n,i,t=0;
	clrscr();

	cout<<"Enter n : ";
	cin>>n;

	for(i=0;i<n;i++)
	{
		cout<<"a["<<i<<"] : ";
		cin>>a[i];
	}

	for(i=0;i<n/2;i++)
	{
		t=a[i];
		a[i]=a[n-1-i];
		a[n-1-i]=t;
	}

	for(i=0;i<n;i++)
	{
		cout<<"\na["<<i<<"] : "<<a[i];
	}

getch();
}