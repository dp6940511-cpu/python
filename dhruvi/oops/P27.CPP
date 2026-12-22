#include<iostream.h>
#include<conio.h>

void main()
{
    int a[10],n,i,j,t;
    clrscr();

    cout<<"Enter size: ";
    cin>>n;

    cout<<"Enter elements: ";
    for(i=0;i<n;i++)
    {
	cout<<"a["<<i<<"]:";
	cin>>a[i];
    }

    for(i=0;i<n-1;i++)
    {
	for(j=0;j<n-1;j++)
	{
	    if(a[j]>a[j+1])
	    {
		t=a[j];
		a[j]=a[j+1];
		a[j+1]=t;
	    }
	}
    }

    for(i=0;i<n;i++)
    {
	cout<<"\n"<<a[i]<<" ";
    }
    getch();
}