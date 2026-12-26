# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-host-directory-picker
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Abstract workspace-directory picking seam (ctx.directoryPicker) for the DeepSeek Harness web GUI host
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:e1871a4bd9491906738df317813344cf5461a1c11aa6fb23324de7b93c8ea2e3
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-host-directory-picker/-/dsh-host-directory-picker-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-host-directory-picker) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Abstract workspace-directory picking seam (ctx.directoryPicker) for the DeepSeek Harness web GUI host

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker

%changelog
%autochangelog
