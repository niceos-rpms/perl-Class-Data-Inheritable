Name:           perl-Class-Data-Inheritable
Version:        0.09
Release:        1%{?dist}
Summary:        Inheritable class data for Perl classes
Summary(ru):    Наследуемые данные класса для Perl
License:        Artistic-1.0-Perl
URL:            https://metacpan.org/pod/Class::Data::Inheritable
Source0:        https://cpan.metacpan.org/authors/id/R/RS/RSHERER/Class-Data-Inheritable-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

Requires:       perl

%description
Class::Data::Inheritable provides a mechanism for declaring class data that is
inherited by subclasses. It offers simple accessors to set and retrieve class
values, and allows subclasses to override inherited values independently.

%description -l ru
Class::Data::Inheritable — модуль для объявления данных (переменных) класса,
которые наследуются подклассами. Он предоставляет простые аксессоры для установки
и получения значений, а также позволяет подклассам переопределять унаследованные
значения независимо друг от друга.

%prep
%setup -q -n Class-Data-Inheritable-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%check
%{__make} test

%install
%make_install

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} %{buildroot}

%files  -f %{name}.files
%doc Changes


%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.09-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
