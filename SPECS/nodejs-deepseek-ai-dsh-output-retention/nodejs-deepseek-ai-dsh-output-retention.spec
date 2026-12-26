# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-output-retention
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Zero-dependency bounded-retention primitive: ItemRetainer/TextRetainer + neutral notice helpers (what did we keep, what did we omit)
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:9d5c620e6568154ece85b4134d75b73d0961ddbc3dcb44a7f29d7393d751c794
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-output-retention/-/dsh-output-retention-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-output-retention) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Zero-dependency bounded-retention primitive: ItemRetainer/TextRetainer + neutral notice helpers (what did we keep, what did we omit)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-output-retention/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-output-retention/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-output-retention

%changelog
%autochangelog
