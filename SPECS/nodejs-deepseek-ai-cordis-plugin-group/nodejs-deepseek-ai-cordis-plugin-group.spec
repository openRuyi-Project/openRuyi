# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-cordis-plugin-group
Version:        1.2.1
Release:        %autorelease
Summary:        Nested plugin group for cordis
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:96d8a2cae3c03870ac133a0a1fdc7f4a1b019141b9e43ee4f858d48cc1864434
Source0:        https://registry.npmjs.org/@deepseek-ai/cordis-plugin-group/-/cordis-plugin-group-1.2.1.tgz
Provides:       npm(@deepseek-ai/cordis-plugin-group) = 1.2.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Nested plugin group for cordis

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-group/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-group/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-group

%changelog
%autochangelog
