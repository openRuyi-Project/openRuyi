# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-brand
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Stateless branded primitive types for the DeepSeek Harness
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:cff84d955985c52c1969fa8bebd1a691935198222fde9b09b58dae325f99f3c1
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-brand/-/dsh-brand-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Stateless branded primitive types for the DeepSeek Harness

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-brand/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-brand/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-brand

%changelog
%autochangelog
