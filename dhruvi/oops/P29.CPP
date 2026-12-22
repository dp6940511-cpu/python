#include<iostream.h>
#include<conio.h>

void main()
{
    int a[10],n,i,j;

    clrscr();

    cout<<"Enter size: ";
    cin>>n;


    for(i=0;i<n;i++)
    {
	cout<<"a["<<i<<"]:";
	cin>>a[i];
    }

    cout<<"Duplicate elements are: ";

    for(i=0;i<n;i++)
    {
	for(j=i+1;j<n;j++)
	{
	    if(a[i]==a[j])
	    {
		cout<<a[i]<<" ";
	    }
	}
    }

getch();
}