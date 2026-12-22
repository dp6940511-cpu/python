#include<iostream.h>
#include<conio.h>
void main()
{
	int a[20],n,i,max;
	clrscr();

	cout<<"Enter n : ";
	cin>>n;

	for(i=0;i<n;i++)
	{
		cout<<"\na["<<i<<"] : ";
		cin>>a[i];
	}

	max=a[0];

	for(i=0;i<n;i++)
	{
		if(max<a[i])
		{
			max=a[i];
		}
	}

	cout<<"Max element in array : "<<max;

getch();
}