# RU: Опциональные тесты.
# EN: Optional tests.
%bcond_with tests

Name:           python3-py
Version:        1.11.0
Release:        1%{?dist}
Summary:        Python3 helper library (py)
Summary(ru):    Вспомогательная библиотека Python (py)
License:        MIT
URL:            https://github.com/pytest-dev/py
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        https://files.pythonhosted.org/packages/98/ff/fec109ceb715d2a6b4c4a85a61af3b40c723a961e8828319fbcb15b868dc/py-%{version}.tar.gz

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

%if %{with tests}
BuildRequires:  python3-pytest
%endif

Requires:       python3

%description
py is a Python helper library used by pytest and related tooling. It provides utilities for
filesystem paths, I/O helpers, and other small building blocks.

%description -l ru
py — вспомогательная библиотека Python, используемая pytest и связанными инструментами. Содержит
утилиты для работы с путями, файловой системой и другие небольшие вспомогательные компоненты.

%prep
%autosetup -n py-%{version}

%build
%pyproject_wheel

%install
%pyproject_install

%if %{with tests}
%check
%{__python3} -m pytest -q
%endif

%files
%defattr(-,root,root,-)
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.11.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
