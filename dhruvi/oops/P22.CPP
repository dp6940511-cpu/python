#include<iostream.h>
#include<conio.h>

void main()
{
    int a[100],n,i,k;
    int l,h,m;
    int f=0;

    clrscr();

    cout<<"Enter number of elements: ";
    cin>>n;


    for(i=0;i<n;i++)
    {
	cout<<"a["<<i<<"] :";
	cin>>a[i];
    }

    cout<<"Enter element to search: ";
    cin>>k;

    l=0;
    h=n-1;

    while(l<=h)
    {
	m=(l+h)/2;

	if(a[m]==k)
	{
	    f=1;
	    break;
	}
	else if(a[m]<k)
	{
	    l=m+1;
	}
	else
	{
	    h=m-1;
	}
    }

    if(f==1)
	cout<<"Element found at position "<<m+1;
    else
	cout<<"Element not found.";
getch();
}