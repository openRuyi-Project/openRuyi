# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-tiny-inflate
Version:        1.0.3
Release:        %autorelease
Summary:        A tiny inflate implementation
License:        MIT
URL:            https://github.com/devongovett/tiny-inflate
VCS:            git:https://github.com/devongovett/tiny-inflate.git
#!RemoteAsset:  sha256:f19909525c6aaf306faeb828274e6bdbb6538f7fe639d812496ca7355d4403d5
Source0:        https://registry.npmjs.org/tiny-inflate/-/tiny-inflate-1.0.3.tgz
Provides:       npm(tiny-inflate) = 1.0.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A tiny inflate implementation

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/tiny-inflate/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/tiny-inflate/package.json

%files
%{_prefix}/lib/node_modules/tiny-inflate

%changelog
%autochangelog
