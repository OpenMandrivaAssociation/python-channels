Name:		python-channels
Version:	4.3.2
Release:	2
Summary:	Brings async, event-driven capabilities to Django.
License:	BSD-3-Clause
Group:		Development/Python
URL:		https://github.com/django/channels
Source0:	channels-4.3.2.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
Brings async, event-driven capabilities to Django.

%prep
%setup -q -n channels-4.3.2

%files
%license LICENSE
%doc README.rst
%{python_sitelib}/channels
%{python_sitelib}/channels-4.3.2.dist-info
