# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-define-lazy-prop
Version:        3.0.0
Release:        %autorelease
Summary:        Define a lazily evaluated property on an object
License:        MIT
URL:            sindresorhus/define-lazy-prop
VCS:            git:sindresorhus/define-lazy-prop.git
#!RemoteAsset:  sha256:5d37e4a7a8d5bab8008f72f663a30e6a801b319441f176c1011092e6e78052d8
Source0:        https://registry.npmjs.org/define-lazy-prop/-/define-lazy-prop-3.0.0.tgz
Provides:       npm(define-lazy-prop) = 3.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Define a lazily evaluated property on an object

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/define-lazy-prop/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/define-lazy-prop/package.json

%files
%{_prefix}/lib/node_modules/define-lazy-prop

%changelog
%autochangelog
