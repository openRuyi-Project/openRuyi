# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-human-signals
Version:        8.0.1
Release:        %autorelease
Summary:        Human-friendly process signals
License:        Apache-2.0
URL:            https://github.com/ehmicky/human-signals
VCS:            git:https://github.com/ehmicky/human-signals.git
#!RemoteAsset:  sha256:7f996733c2f991bf316981d23640315cd61f6e626b38e3bdafe6182cb4533663
Source0:        https://registry.npmjs.org/human-signals/-/human-signals-8.0.1.tgz
Provides:       npm(human-signals) = 8.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Human-friendly process signals

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/human-signals/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/human-signals/package.json

%files
%{_prefix}/lib/node_modules/human-signals

%changelog
%autochangelog
